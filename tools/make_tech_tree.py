"""Anh cay cong nghe cho tung phe, trinh bay kieu mentalomega.com: "cong trinh can co -> thu mo ra".

Du lieu doc thang tu rules (ban goc + mod) nen khong lech voi game. Cameo goc lay tu MIX cua game,
vi vay anh ra CO hinh cua game: dung de xem, khong dua len repo.

    python3 tools/make_tech_tree.py <thu muc INI nen> <thu muc game co *.mix> <thu muc anh ra>
"""
import io, os, re, sys

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_hud_xoviet as H

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
PHE = [('United States', 'Americans', 'GACNST', 'United States'), ('European Coalition', 'French', 'GACNST', 'European Coalition'),
       ('Pacific Coalition', 'Alliance', 'GACNST', 'Pacific Coalition'), ('Russia', 'Russians', 'NACNST', 'Russia'),
       ('Latin Union', 'Confederation', 'NACNST', 'Latin Union'), ('Eastern Bastion', 'Africans', 'NACNST', 'Eastern Bastion')]
CHUNG = ('BARRACKS', 'FACTORY', 'POWER', 'RADAR', 'TECH', 'PROC')


def doc_ini(*files):
    d = {}
    for f in files:
        cur = None
        for line in open(f, encoding='latin1'):
            line = line.split(';')[0].strip()
            m = re.match(r'^\[([^\]]+)\](?::\[([^\]]+)\])?', line)
            if m:
                cur = m[1]; s = d.setdefault(cur, {})
                if m[2]: s.setdefault('$p', m[2])
            elif cur and '=' in line:
                k, v = line.split('=', 1); k = k.strip()
                d[cur]['+%d' % len(d[cur]) if k == '+' else k] = v.strip()
    return d


def lay(d, s, k, n=0):
    x = d.get(s, {})
    if k in x: return x[k]
    return lay(d, x['$p'], k, n + 1) if '$p' in x and n < 5 else None


def ds(v): return [x.strip() for x in (v or '').split(',') if x.strip()]


def muc_luc(d, out):
    """gom moi file trong MIX (ke ca MIX long) theo ma"""
    from ra2mix import reader as r, cccrypto, const
    h, es, data = r.read_file_info(None, d)
    b = (const.MIN_HEADER_SIZE if h.flags is None else const.HEADER_SIZE) + const.FILE_ENTRY_SIZE * len(es)
    if r._header_is_encrypted(h): b += const.SIZE_OF_ENCRYPTED_KEY + cccrypto.get_decryption_block_sizing(h.file_count)[1]
    parts = {e.id & 0xffffffff: data[b + e.offset:b + e.offset + e.size] for e in es}
    out.update(parts); return parts


def game_files(thu_muc):
    out = {}
    long = ('cameo.mix', 'cameomd.mix', 'cache.mix', 'cachemd.mix')
    for ten in ('ra2.mix', 'language.mix', 'ra2md.mix', 'langmd.mix'):
        p = os.path.join(thu_muc, ten)
        if not os.path.isfile(p): continue
        top = muc_luc(open(p, 'rb').read(), out)
        for n in long:
            if H.MA(n) in top: muc_luc(top[H.MA(n)], out)
    return out


class Du_lieu:
    def __init__(s, nen, game):
        s.R = doc_ini(os.path.join(nen, 'rulesmd.ini'), os.path.join(ROOT, 'mod', 'rulesmod.ini'))
        s.A = doc_ini(os.path.join(nen, 'artmd.ini'), os.path.join(ROOT, 'mod', 'artmod.ini'))
        s.mix = game_files(game)
        s.P = H.bang_mau(s.mix[H.MA('cameo.pal')])
        s.assets = {f.lower(): os.path.join(r, f) for r, _, fs in os.walk(os.path.join(ROOT, 'assets')) for f in fs}
        g = s.R['General']
        s.chung = {k: ds(g.get('Prerequisite' + k.title())) for k in CHUNG}
        for k, v in s.R.get('GenericPrerequisites', {}).items(): s.chung[k.upper()] = ds(v)

    def g(s, u, k): return lay(s.R, u, k)

    def dsach(s, k): return list(dict.fromkeys(v for kk, v in s.R.get(k, {}).items() if kk != '$p'))

    def hop_phe(s, u, c):
        t = s.g(u, 'TechLevel')
        if not t or not t.isdigit() or not 0 < int(t) <= 10 or c not in ds(s.g(u, 'Owner')): return False
        if any(s.g(u, 'RequiresStolen' + x + 'Tech') == 'yes' for x in ('Allied', 'Soviet', 'Third')) or s.g(u, 'Prerequisite.StolenTechs'): return False
        rq = ds(s.g(u, 'RequiredHouses'))
        return (not rq or c in rq) and c not in ds(s.g(u, 'ForbiddenHouses'))

    def giai(s, p, co):
        """mot muc Prerequisite -> cong trinh cu the ma phe nay co, hoac None"""
        if p.upper() in s.chung: return next((x for x in s.chung[p.upper()] if x in co), None)
        return p if p in co else None

    def xay_duoc(s, c, goc):
        co = [goc]
        ung = [u for u in s.dsach('BuildingTypes') if s.hop_phe(u, c) and s.g(u, 'BuildCat') != 'Wall' and s.g(u, 'Wall') != 'yes']
        them = True
        while them:
            them = False
            for u in ung:
                if u not in co and ds(s.g(u, 'Prerequisite')) and all(s.giai(p, co) for p in ds(s.g(u, 'Prerequisite'))): co.append(u); them = True
        return co

    def can(s, u, co, goc):
        req = [s.giai(p, co) for p in ds(s.g(u, 'Prerequisite'))]
        if not req or None in req: return None
        req = list(dict.fromkeys(req))
        return tuple(x for x in req if x != goc) or (goc,)

    def cameo(s, u=None, sw=None):
        if sw:
            pcx, shp = s.g(sw, 'SidebarPCX'), s.g(sw, 'SidebarImage')
        else:
            img = s.g(u, 'Image') or u
            pcx, shp = lay(s.A, img, 'CameoPCX'), lay(s.A, img, 'Cameo')
        if pcx and pcx.lower() in s.assets: return Image.open(s.assets[pcx.lower()]).convert('RGB')
        b = s.mix.get(H.MA((shp or '') + '.shp'))
        if not b: return None
        return Image.fromarray(s.P[H.doc_shp(b)[2][0]].astype('uint8'), 'RGB')

    def ten(s, u): return s.g(u, 'Name') or u


W_O, H_O, LE = 128, 106, 5         # o cameo: 2x cua 60x48 cong khung
MOI_HANG = 5


def font(n, dam=True):
    return ImageFont.truetype(os.path.join(ROOT, 'launcher', 'Resources', 'ChakraPetch-%s.ttf' % ('Bold' if dam else 'SemiBold')), n)


def khung(D, anh, x, y, mau, img, ten, thieu):
    d = ImageDraw.Draw(anh)
    d.rounded_rectangle((x, y, x + 124, y + 100), 7, fill=(8, 10, 16), outline=mau, width=3)
    if img: anh.paste(img.resize((120, 96), Image.LANCZOS), (x + 2, y + 2))
    else:
        if ten != 'Construction Yard': thieu.append(ten)        # san xay dung vua khong co cameo, ve o chu
        tu, dong = ten.split(), ['']
        for t in tu:
            if d.textlength((dong[-1] + ' ' + t).strip(), font=font(14)) > 112: dong.append('')
            dong[-1] = (dong[-1] + ' ' + t).strip()
        for i, l in enumerate(dong[:4]): d.text((x + 62, y + 50 - 8 * len(dong) + 16 * i + 8), l, font=font(14), fill=(230, 232, 240), anchor='mm')


def muc_do(D, u): return (int(D.g(u, 'TechLevel') or 0), int(D.g(u, 'Cost') or 0))


def hang_cua_phe(D, c, goc):
    """[(ten muc, [(cong trinh can, [(cameo, ten)])])], [nang cap tu dong]"""
    co = D.xay_duoc(c, goc)
    muc = []

    def nhom(units):
        g = {}
        for u in units:
            req = D.can(u, co, goc)
            if req: g.setdefault(frozenset(req), (req, []))[1].append(u)
        rows = sorted(g.values(), key=lambda r: (len(r[0]), min(muc_do(D, u) for u in r[1])))
        return [(req, [(D.cameo(u), D.ten(u)) for u in sorted(us, key=lambda u: muc_do(D, u))]) for req, us in rows]

    nha = [u for u in co if u != goc]
    muc.append(('STRUCTURES', nhom([u for u in nha if D.g(u, 'BuildCat') != 'Combat'])))
    muc.append(('DEFENSES', nhom([u for u in nha if D.g(u, 'BuildCat') == 'Combat'])))
    linh = [u for u in D.dsach('InfantryTypes') if D.hop_phe(u, c)]
    xe = [u for u in D.dsach('VehicleTypes') if D.hop_phe(u, c)]
    muc.append(('INFANTRY', nhom(linh)))
    muc.append(('VEHICLES', nhom([u for u in xe if D.g(u, 'Naval') != 'yes'])))
    muc.append(('AIRCRAFT', nhom([u for u in D.dsach('AircraftTypes') if D.hop_phe(u, c)])))
    muc.append(('NAVY', nhom([u for u in xe if D.g(u, 'Naval') == 'yes'])))
    sw, nang = {}, []
    for b in co:
        ten_sw = [D.g(b, 'SuperWeapon'), D.g(b, 'SuperWeapon2')] + ds(D.g(b, 'SuperWeapons'))
        for w in ten_sw:
            if not w or w == 'none': continue
            rq, fb = ds(D.g(w, 'SW.RequiredHouses')), ds(D.g(w, 'SW.ForbiddenHouses'))
            if (rq and c not in rq) or c in fb: continue
            ten, aux = D.g(w, 'Name') or w, ds(D.g(w, 'SW.AuxBuildings'))
            if '(AI)' in ten: continue
            if D.g(w, 'SW.ShowCameo') == 'no':
                if (ten, b) not in nang: nang.append((ten, b))
                continue
            if aux and not all(a in co for a in aux): continue
            ten = {'N U K E !!!': 'Nuclear Missile', 'American Paratrooper Drop': 'Airborne'}.get(ten, ten)
            req = tuple(dict.fromkeys([b] + aux))
            if ten not in sw or len(req) < len(sw[ten][0]): sw[ten] = (req, w)
    g = {}
    for ten, (req, w) in sw.items(): g.setdefault(req, []).append((D.cameo(sw=w), ten))
    muc.append(('SUPPORT POWERS', [(req, o) for req, o in sorted(g.items(), key=lambda r: len(r[0]))]))
    return [m for m in muc if m[1]], [(t, D.ten(b)) for t, b in nang]


def ve(D, ten_phe, c, goc, bieu_tuong):
    muc, nang = hang_cua_phe(D, c, goc)
    mau = (38, 132, 255) if goc == 'GACNST' else (232, 52, 40)
    so_can = max(len(req) for _, rows in muc for req, _ in rows)
    x_mui = 12 + so_can * W_O
    x_ra = x_mui + 62
    rong_cot = x_ra + MOI_HANG * W_O + 12

    def cao(m): return 40 + sum(((len(o) - 1) // MOI_HANG + 1) * H_O + 10 for _, o in m[1])

    # hai cot: nha va chieu ben trai, quan ben phai (nhu MO tach Structures / Infantry / Units)
    trai = [m for m in muc if m[0] in ('STRUCTURES', 'DEFENSES', 'SUPPORT POWERS')]
    phai = [m for m in muc if m not in trai]
    cao_nang = 30 + 26 * len(nang) if nang else 0
    H_anh = 96 + max(sum(map(cao, trai)) + cao_nang, sum(map(cao, phai))) + 20
    anh = Image.new('RGB', (rong_cot * 2 + 20, H_anh), (14, 16, 24))
    d = ImageDraw.Draw(anh)
    d.rectangle((0, 0, anh.width, 76), fill=(24, 28, 42)); d.rectangle((0, 76, anh.width, 80), fill=mau)
    x = 20
    icon = os.path.join(ROOT, 'launcher', 'Resources', bieu_tuong + 'icon.png')
    if os.path.isfile(icon):
        anh.paste(Image.open(icon).convert('RGB').resize((104, 64), Image.NEAREST), (x, 7)); x += 124
    d.text((x, 38), ten_phe.upper() + '  -  TECH TREE', font=font(40), fill=(240, 242, 250), anchor='lm')
    thieu = []
    for cot, ds_muc in enumerate((trai, phai)):
        X, y = cot * (rong_cot + 20), 96
        for ten_muc, rows in ds_muc:
            d.text((X + 14, y + 4), ten_muc, font=font(24), fill=mau)
            d.line((X + 14, y + 34, X + rong_cot - 14, y + 34), fill=(52, 60, 84), width=2)
            y += 40
            for req, o in rows:
                for i, b in enumerate(req):
                    bx = X + 12 + i * W_O
                    khung(D, anh, bx, y, mau, D.cameo(b), D.ten(b).replace('Allied ', '').replace('Soviet ', '') if b == goc else D.ten(b), thieu)
                    if i:
                        d.rectangle((bx - 11, y + 44, bx + 7, y + 56), fill=(240, 242, 250)); d.rectangle((bx - 8, y + 41, bx + 4, y + 59), fill=(240, 242, 250))
                        d.rectangle((bx - 9, y + 46, bx + 5, y + 54), fill=mau); d.rectangle((bx - 6, y + 43, bx + 2, y + 57), fill=mau)
                ax = X + 12 + len(req) * W_O
                d.rectangle((ax - 2, y + 34, X + x_mui + 22, y + 66), fill=mau)
                d.polygon([(X + x_mui + 22, y + 18), (X + x_mui + 54, y + 50), (X + x_mui + 22, y + 82)], fill=mau)
                for i, (img, ten) in enumerate(o):
                    khung(D, anh, X + x_ra + (i % MOI_HANG) * W_O, y + (i // MOI_HANG) * H_O, mau, img, ten, thieu)
                y += ((len(o) - 1) // MOI_HANG + 1) * H_O + 10
        if cot == 0 and nang:
            d.text((X + 14, y + 4), 'AUTOMATIC UPGRADES', font=font(20), fill=mau); y += 32
            for t, b in nang:
                d.text((X + 22, y), f'{t}  (comes with {b})', font=font(18, False), fill=(220, 224, 236)); y += 26
    return anh, thieu


def main(argv=None):
    a = sys.argv[1:] if argv is None else argv
    if len(a) != 3: raise SystemExit(__doc__)
    D = Du_lieu(a[0], a[1]); os.makedirs(a[2], exist_ok=True)
    for ten, c, goc, icon in PHE:
        anh, thieu = ve(D, ten, c, goc, icon)
        p = os.path.join(a[2], 'tech-' + ten.lower().replace(' ', '-') + '.png'); anh.save(p, optimize=True)
        print(p, anh.size, 'thieu cameo:', sorted(set(thieu)) or 'khong')


if __name__ == '__main__': main()
