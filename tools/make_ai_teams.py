"""Viet kich ban tan cong cua may cho phe khong con mua duoc quan goc cua game.

  python3 tools/make_ai_teams.py <aimd.ini goc> <rulesmd.ini goc>     ghi lai khoi tu sinh o cuoi mod/aimod.ini
  python3 tools/make_ai_teams.py <aimd.ini goc> <rulesmd.ini goc> --check   chi bao kich ban con hong

Game khong loai doi co quan bi khoa: doi do van chiem cho roi nam cho mai, nen phe My (khong co GI, Grizzly, Harrier...)
gan nhu khong danh. Cach sua: giu chien thuat, trong so va si so goc, chi thay quan (bang THAY)."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); AIMOD = os.path.join(ROOT, 'mod', 'aimod.ini')
MO, DONG = '; >>> tu sinh boi tools/make_ai_teams.py, dung sua tay', '; <<< het phan tu sinh'
EU = ('Germans', 'French', 'British'); YR = ('YuriCountry',); SOV = ('Russians', 'Confederation', 'Africans', 'Arabs'); ALL = ('Americans', 'Alliance') + EU
NHOM = {'US': ('Americans',), 'PA': ('Alliance',), 'EU': EU, 'RU': ('Russians',), 'LA': ('Confederation',), 'DA': ('Africans', 'Arabs')}; DA = NHOM['DA']
THAY = {
    'US': dict(E1='USRNGR', GGI='USTHNT', MTNK='USBDG', FV='USBRD', SREF='USSKYH', MGTK='USM1', ORCA='USF22', ROBO='USROBO', DOG='ADOG'),
    'PA': dict(ORCA='BEAG', MTNK='PAMIZ', MGTK='PAMIZ', FV='PATNG', SREF='PAZEP', BFRT='PABFR', DOG='ADOG'), 'EU': dict(MTNK='EULNC', FV='EUBST', ROBO='TNKD', DOG='ADOG'), 'RU': dict(HTK='SVMDV', SHK='SVVOLT'), 'LA': dict(SCHP='LTCLB', SUB='LTPRN'), 'DA': dict(SCHP='ZEP')}
# Doi co Battle Fortress: xe cho linh khong co ban tuong duong, dung doi xe tang cap 3 voi kich ban cua doi "2 Battle Forts"
PHAO_DAI = {'US': {'M': [(2, 'USM1'), (1, 'USSKYH'), (1, 'USLBK')], 'H': [(4, 'USM1'), (2, 'USSKYH'), (1, 'USLBK')]},
            'EU': {'M': [(2, 'EUPGS')], 'H': [(3, 'EUPGS'), (1, 'SREF')]}}
VAT = {'PA': {'BFRT': 'PABFR'}, 'US': {'GAROBO': 'AMRADR', 'BFRT': 'USORBT', 'GATECH/BF': 'USORBT'}, 'EU': {'GAROBO': 'GAAIRC', 'BFRT': 'GACWSP', 'GATECH/BF': 'GACWSP'}}
BF_GOC = '044091AC-G'
# Bat ca muc De (ban 143): Mental Omega cung cho may De dung mot phan ba so doi, neu khong thi choi muc De khong bao gio gap quan moi.
# Doi rieng cua phe: ten, phe, nha phai co, cap, quan, doi goc muon chien thuat, trong so
THEM = [('America Combined Arms', NHOM['US'], 'USARMY', 3, [(4, 'USRNGR'), (3, 'USTHNT'), (2, 'USMTR'), (1, 'USCMED')], '0617FC8C-G', 50),
        ('America Apaches', NHOM['US'], 'USORBT', 6, [(2, 'USAPCH')], '09B4F12C-G', 60),
        ('America Thunderbirds', NHOM['US'], 'GATECH', 9, [(2, 'USTHBD')], '0CAC9EFC-G', 50),
        ('America Laser Cruisers', NHOM['US'], 'GAYARD', 7, [(2, 'USLCR'), (1, 'DEST')], '0CA1E67C-G', 40),
        ('Russia Molniya Group', NHOM['RU'], 'NAYARD', 7, [(2, 'SVMLN'), (2, 'HYD')], '0CA18BAC-G', 50), ('Russia Akula Bombard', NHOM['RU'], 'NAYARD', 9, [(2, 'SVAKL')], '0EC2038C-G', 50),
        ('Eastern Voevoda Group', ('Africans', 'Arabs'), 'NAYARD', 6, [(2, 'EBVVD'), (2, 'HYD')], '0CA18BAC-G', 50), ('Soviet Smoke Escort', SOV, 'NAYARD', 6, [(1, 'SVTMN'), (3, 'HYD')], '0CA18BAC-G', 30),
        ('Europe Prism Vessels', EU, 'GAYARD', 6, [(3, 'EUPRV'), (1, 'DEST')], '0CA1E67C-G', 45), ('Pacific Cryo Sharks', NHOM['PA'], 'GAYARD', 6, [(3, 'PACSH'), (1, 'DEST')], '0CA1E67C-G', 45),
        ('America Aegis Column', NHOM['US'], 'USLRLAB', 9, [(1, 'USAIT'), (3, 'USBDG'), (1, 'USLBK')], '0CABE7DC-G', 60),
        ('Europe Prism Troopers', EU, 'USARMY', 4, [(3, 'EUPRT'), (3, 'GGI')], '0617FC8C-G', 50),
        ('Europe Lancer Column', EU, 'GAAIRC', 5, [(4, 'EULNC'), (2, 'EUBST')], '0CABE7DC-G', 60),
        ('Pacific Tachira Assault', NHOM['PA'], 'PACRYO', 9, [(1, 'PATCF'), (2, 'PAMIZ'), (2, 'PATNG')], '0CABE7DC-G', 60),
        ('Pacific Siege Column', NHOM['PA'], 'GAROBO', 5, [(2, 'PAZEP'), (3, 'PAMIZ'), (2, 'PAFBK')], '0A6E210C-G', 60), ('Pacific Hwarang Squad', NHOM['PA'], 'GAAIRC', 4, [(4, 'PAGRN'), (3, 'E1')], '0617FC8C-G', 60), ('Pacific Frost Column', NHOM['PA'], 'GAAIRC', 5, [(3, 'PAFBK'), (4, 'PAMIZ')], '0A6E210C-G', 60),
        # Ban 144: bay don vi moi. Hai xe cap 4 di kem xe tang giu cho, vi chung khong ban duoc ke dich ap sat.
        ('Russia Spetsnaz Squad', NHOM['RU'], 'NATECH', 7, [(3, 'SVSPZ'), (4, 'E2')], '0617FC8C-G', 50), ('Eastern Rad Breachers', DA, 'EBNHRT', 7, [(3, 'EBRSG'), (1, 'SVLIQ')], '0617FC8C-G', 50),
        ('Europe SAS Squad', EU, 'GAAIRC', 6, [(3, 'EUSAS'), (2, 'ADOG')], '0617FC8C-G', 45), ('Pacific Samurai Squad', NHOM['PA'], 'GAAIRC', 6, [(3, 'PASAM'), (2, 'E1')], '0617FC8C-G', 45),
        ('Eastern Atomgrad Column', DA, 'EBNCNV', 9, [(2, 'EBATG'), (3, 'EBBGT')], '0CABE7DC-G', 60), ('Latin Caldera Column', NHOM['LA'], 'LTNAPS', 9, [(2, 'LTCLD'), (4, 'LTJAG')], '0CABE7DC-G', 60),
        ('Europe Bulwark Column', EU, 'GACWSP', 9, [(1, 'EUBLW'), (3, 'EULNC'), (1, 'EUBST')], '0CABE7DC-G', 60),
        ('Pacific Ashigaru Squad', NHOM['PA'], 'GATECH', 7, [(3, 'PAFAG'), (2, 'GGI')], '0617FC8C-G', 50),                                                # ban 145
        # Ban 146: hero di cung ho ve. Chi co mot nguoi nen doi goi thua (45), khong chiem cho cua doi hinh chinh.
        ('Europe Commander Valen', EU, 'GACWSP', 10, [(1, 'EUVAL'), (3, 'EUPRT')], '0617FC8C-G', 45), ('Pacific Yukino', NHOM['PA'], 'PACRYO', 10, [(1, 'PAYUK'), (3, 'PAFAG')], '0617FC8C-G', 45),
        ('Eastern Commissar Orlov', DA, 'EBNCNV', 10, [(1, 'EBORL'), (2, 'EBRSG')], '0617FC8C-G', 45),                                                  # ban 161
        ('Latin Comandante Reyes', NHOM['LA'], 'LTNAPS', 10, [(1, 'LTREY'), (3, 'SVBRAND')], '0617FC8C-G', 45),                                         # ban 164
        # Ban 143: day AI dung moi don vi con bo quen. Doi hinh, dieu kien va muc uu tien theo doi tuong duong cua Mental Omega.
        # Doi tau lay xuong dong tau lam dieu kien: ban do khong co bien thi khong bao gio goi, khoi chiem cho cua doi khac.
        ('America SEAL Squad', NHOM['US'], 'AMRADR', 6, [(3, 'GHOST'), (2, 'ADOG')], '0617FC8C-G', 30), ('Allied SEAL Squad', NHOM['PA'] + EU, 'GAAIRC', 6, [(3, 'GHOST'), (2, 'ADOG')], '0617FC8C-G', 30),
        ('America Humvee Raid', NHOM['US'], 'GAWEAP', 2, [(3, 'USHMV')], '0CA48EFC-G', 30), ('America PeaceTroopers', NHOM['US'], 'USORBT', 8, [(3, 'USPTRO'), (2, 'USTHNT'), (1, 'USCMED')], '0617FC8C-G', 50),
        ('Allied Carrier Group', ALL, 'GAYARD', 9, [(1, 'CARRIER'), (1, 'AEGIS'), (2, 'DEST')], '0CAC330C-G', 40), ('Allied Dolphins', ALL, 'GAYARD', 6, [(2, 'DLPH'), (2, 'DEST')], '0CA1E67C-G', 30),
        ('Europe Snipers', EU, 'USARMY', 5, [(2, 'SNIPE'), (3, 'E1'), (1, 'USCMED')], '0617FC8C-G', 40), ('Europe Radar Raid', EU, 'GAWEAP', 3, [(2, 'EURDT'), (2, 'EUBST')], '09B4FB7C-G', 30),
        ('Europe Chrono Column', EU, 'GATECH', 8, [(2, 'EUCHT'), (3, 'EULNC')], '0CABE7DC-G', 50),
        ('Pacific Hayate Raid', NHOM['PA'], 'GAWEAP', 2, [(3, 'PAHAY')], '0CA48EFC-G', 30),
        ('Pacific Loaded Tachira', NHOM['PA'], 'PACRYO', 9, [(1, 'PATCF'), (2, 'GGI'), (2, 'GHOST')], '07C257EC-G', 50),
        ('Russia Boris', NHOM['RU'], 'SVURAL', 10, [(1, 'BORIS'), (2, 'SVVOLT')], '09B52C8C-G', 45), ('Russia Flame Troopers', NHOM['RU'], 'SVCOMM', 5, [(4, 'SVFLMT'), (5, 'E2')], '0F71A013-G', 40),
        ('Russia Repair Column', NHOM['RU'], 'NAWEAP', 5, [(4, 'HTNK'), (1, 'SVKROT')], '0CABE7DC-G', 45), ('Eastern Repair Column', ('Africans', 'Arabs'), 'NAWEAP', 5, [(4, 'EBBGT'), (1, 'SVKROT')], '0CABE7DC-G', 45),
        ('Latin Repair Column', NHOM['LA'], 'NAWEAP', 5, [(5, 'LTJAG'), (1, 'SVKROT')], '0CABE7DC-G', 45),
        ('Soviet Morzh Assault', NHOM['RU'] + DA, 'NARADR', 5, [(3, 'SVMRZ')], '0C31CA7C-G', 50), ('Soviet Morzh Siege', NHOM['RU'] + DA, 'NARADR', 8, [(2, 'SVMRZ'), (2, 'V3')], '0CA1683C-G', 40),
        ('Latin Morzh Assault', NHOM['LA'], 'NARADR', 5, [(3, 'SVMRZL')], '0C31CA7C-G', 50), ('Latin Morzh Siege', NHOM['LA'], 'LTWLAB', 8, [(2, 'SVMRZL'), (2, 'LTVUL')], '0CA1683C-G', 40),
        ('Russia Demolition Truck', NHOM['RU'], 'NARADR', 10, [(1, 'DTRUCK')], '0CACCB7C-G', 40), ('Latin Blast Runners', NHOM['LA'], 'NARADR', 10, [(2, 'SVBRN')], '0CACCB7C-G', 40),
        ('Eastern Warhead Carrier', ('Arabs',), 'NARADR', 10, [(1, 'SVWHC')], '0CACCB7C-G', 40), ('Europe Tank Destroyers', ('French', 'British'), 'GAWEAP', 5, [(3, 'TNKD'), (2, 'EUBST')], '0CABE7DC-G', 50),
        # Ban 171: don vi moi cua Yuri. BSUB (Nautilus) da co san trong doi goc cua game
        ('Yuri Crossbow Squad', YR, 'YABRCK', 2, [(4, 'YXBOW'), (4, 'INIT')], '0617FC8C-G', 40), ('Yuri Scorpio Pack', YR, 'YAWEAP', 3, [(2, 'YSCOR'), (3, 'LTNK')], '0CABE7DC-G', 40),
        ('Yuri Omen Flight', YR, 'YATECH', 8, [(2, 'YOMEN')], '09B4F12C-G', 40), ('Yuri Erebus Bombard', YR, 'YAYARD', 9, [(2, 'YEREB')], '0EC2038C-G', 35)]
# May khong can biet mua: do an cap cong nghe moi co, xe va tau cho linh (may khong do bo), don vi chua ai co
KHONG_DAY = {'YURI', 'PTROOP', 'CIVAN', 'CCOMAND', 'SAPC', 'LCRF', 'SHAD'}


def read(p, o=None):
    o = {} if o is None else o; c = None
    for l in open(p, encoding='latin1'):
        l = l.split(';')[0].strip()
        if l.startswith('['): c = o.setdefault(l[1:l.index(']')], {})
        elif '=' in l and c is not None: k, v = l.split('=', 1); k = k.strip(); c[f'+{len(c)}' if k == '+' else k] = v.strip()
    return o


def units(ai, team):
    tf = ai.get(ai.get(team, {}).get('TaskForce', ''), {})
    return [(int(v.split(',')[0]), v.split(',')[1].strip()) for k, v in tf.items() if k.isdigit() and ',' in v]


def buyable(D, u, h):
    d = D.get(u, {}); n = lambda k: [x.strip() for x in d.get(k, '').split(',') if x.strip()]
    if u not in D or int(d.get('TechLevel', '-1')) < 0 or h not in n('Owner') or h in n('ForbiddenHouses'): return False
    return not n('RequiredHouses') or h in n('RequiredHouses')


def triggers(ai, side, houses):
    for k, v in ai['AITriggerTypes'].items():
        f = v.split(',')
        if len(f) >= 18 and (f[2] in houses or f[2] == '<all>' and int(f[12]) in (0, side)): yield k, f


def broken(ai, D):
    """[(id, ten, phe, quan khong mua duoc)]"""
    r = []
    for side, houses in ((1, ALL), (2, SOV)):
        for k, f in triggers(ai, side, houses):
            for h in houses if f[2] == '<all>' else (f[2],):
                m = {u for t in (f[1], f[14]) for _, u in units(ai, t) if not buyable(D, u, h)}
                if m: r.append((k, f[0], h, sorted(m)))
    return r


def forgotten(ai, D):
    """{phe: don vi mua duoc ma khong doi nao cua may goi toi}"""
    r = {}
    for side, houses in ((1, ALL), (2, SOV), (3, YR)):
        for h in houses:
            co = {u for _, f in triggers(ai, side, (h,)) for t in (f[1], f[14]) for _, u in units(ai, t)}
            m = [u for l in ('InfantryTypes', 'VehicleTypes', 'AircraftTypes') for u in dict.fromkeys(D[l].values()) if buyable(D, u, h) and int(D[u]['TechLevel']) <= 10 and u not in co | KHONG_DAY and not (h in YR and u in ('FLAKT', 'YDOG', 'YADOG', 'YHVR'))]
            if m: r[h] = m
    return r


def generate(ai, D):
    n = [0]; doi, quan, kb, moi = {}, {}, [], []
    def ma(): n[0] += 1; return f'0F71B{n[0]:03X}-G'
    def nhom(h): return next(g for g, x in NHOM.items() if h in x)
    def thay(team, g, kho):
        if team == '<none>': return team
        us = units(ai, team); h = NHOM[g][0]
        if all(buyable(D, u, h) for _, u in us): return team
        goc = team
        if g in PHAO_DAI and any(u == 'BFRT' for _, u in us): ds = PHAO_DAI[g][kho]; goc = BF_GOC; khoa = (g, 'BF', kho)
        else:
            c = {}
            for x, u in us: u = u if buyable(D, u, h) else THAY[g][u]; c[u] = c.get(u, 0) + x
            if g == 'RU' and 'SVMDV' in c and {'SENGINEER', 'IVAN'} & set(c): c = {u: 3 if u in ('SENGINEER', 'IVAN') else x for u, x in c.items()}      # Medved cho 3
            if 'LTPRN' in c: c['LTPRN'] = 5                                                      # xuong mong va re hon tau ngam: 5 thay cho 3
            ds = [(x, u) for u, x in c.items()]; khoa = (g, team)
        if khoa not in doi:
            tf = quan.get(tuple(ds)) or quan.setdefault(tuple(ds), ma()); doi[khoa] = (ma(), goc, tf, f"{NHOM[g][0]} {ai[goc]['Name']}" if khoa[1] != 'BF' else f'{NHOM[g][0]} Heavy Armor {kho}')
        return doi[khoa][0]
    for side, houses in ((1, ALL), (2, SOV)):
        for k, f in list(triggers(ai, side, houses)):
            owners = houses if f[2] == '<all>' else (f[2],)
            if all(buyable(D, u, h) for h in owners for t in (f[1], f[14]) for _, u in units(ai, t)): continue
            kho = 'H' if f[17] == '1' and f[16] == '0' else 'M'; bf = any(u == 'BFRT' for t in (f[1], f[14]) for _, u in units(ai, t))
            for i, h in enumerate(owners):
                g = nhom(h) if h in sum(NHOM.values(), ()) else None; x = list(f); x[2] = h
                if g: x[1], x[14] = thay(f[1], g, kho), thay(f[14], g, kho); x[5] = VAT.get(g, {}).get(f[5] + '/BF' if bf and f[5] == 'GATECH' else f[5], f[5])
                if f[5] == 'BFRT' and x[5] not in ('BFRT', 'PABFR'): x[6] = '01' + x[6][2:]; x[7:10] = ['60.000000', '10.000000', '70.000000']                              # dem nha thay vi dem 4 phao dai
                kb.append(f"{k if not i else ma()}={','.join(x)}")
    for ten, houses, nha, cap, ds, goc, w in THEM:
        doi[ten] = (ma(), goc, quan.setdefault(tuple(ds), ma()), ten)
        kb += [f"{ma()}={ten} {h},{doi[ten][0]},{h},{cap},1,{nha},01000000030{'0' * 53},{w}.000000,10.000000,70.000000,1,0,{3 if houses == YR else 2 if houses[0] in SOV else 1},0,<none>,1,1,1" for h in houses]
    o = [MO, '[AITriggerTypes]'] + kb + ['', '[TaskForces]'] + [f'+={i}' for i in quan.values()] + ['', '[TeamTypes]'] + [f'+={d[0]}' for d in doi.values()] + ['']
    for ds, i in quan.items(): o += [f'[{i}]', 'Name=' + ', '.join(f'{x} {u}' for x, u in ds)] + [f'{j}={x},{u}' for j, (x, u) in enumerate(ds)] + ['Group=-1', '']
    for i, goc, tf, ten in doi.values(): o += [f'[{i}]'] + [f'{a}=' + {'Name': ten, 'TaskForce': tf}.get(a, b) for a, b in ai[goc].items()] + ['']
    return '\n'.join(o + [DONG, ''])


if __name__ == '__main__':
    aim, rul = sys.argv[1:3]; D = read(os.path.join(ROOT, 'mod', 'rulesmod.ini'), read(rul)); s = open(AIMOD, encoding='utf8').read()
    if '--check' not in sys.argv:
        s = re.sub(rf'(?s)\n*{re.escape(MO)}.*?{re.escape(DONG)}\n', '\n', s); open(AIMOD, 'w', encoding='utf8').write(s)
        khoi = generate(read(AIMOD, read(aim)), D); open(AIMOD, 'w', encoding='utf8').write(s.rstrip() + '\n\n' + khoi)
    b = broken(read(AIMOD, read(aim)), D); print(len(b), 'kich ban hong'); [print(' ', *x) for x in b]
    q = forgotten(read(AIMOD, read(aim)), D); print('khong ai day:', q or 'het'); sys.exit(bool(b or q))
