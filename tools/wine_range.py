"""Bai ban tu cham diem, chay trong game that (Wine, docs/AUTO_TEST.md).

  python3 tools/wine_range.py map  <game> <rulesmd.ini goc> <lo 0-6>      ghi spawnmap.ini va spawn.ini
  python3 tools/wine_range.py cham <rulesmd.ini goc> <locals.ini> [...]   so giay do trong game voi giay tinh tay

Moi don vi dung truoc mot bia: V xe Grizzly, I linh GI, B Pillbox, A Kirov (bai 0-5: dau duoi dat; bai 6: dang bay).
Bia chet thi trigger ghi so giay cua tran vao bien. Bam phim "Save Variables to File" (Phobos, can [GlobalControls]
DebugKeysEnabled=true va mot phim trong KEYBOARDMD.INI) de game ghi ra locals.ini.
Lo 0-2 tan binh, 3-5 tinh nhue, 6 phong khong. V3, Skyhammer khong tu ban khi dung gac (CanPassiveAquire=no, nhu MO)."""
import base64, math, os, re, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ttk_table import damage_factor
from veterancy_table import load, num

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); A, B = '<Player @ A>', '<Player @ B>'
LINH = 'GGI EUPRT TANY USRNGR USTHNT USMTR USPTRO USCMED SVVOLT LTCML SVBMB SVBRAND SVLIQ SVFLMT SVBRANDN SVBMBN SVLIQN CLEG E2 SHK DESO JUMPJET'.split()
XE = 'USBDG USBRD USM1 USM1L USHMV USROBO USROBOL HTNK LTJAG EBBGT EUPGS EUCHT EUCHTL HTK SVMDV HARV APOC USAPCH USAPCHL SCHP SVMRZ SVMRZL SVMRZW EURDT EBVNM TTNK LTCLB LTCLBN LTVUL LTVUM LTMST EBSTR USLBK USLBKL'.split()
XA = 'V3 EBSVG USSKYH SREF'.split(); NHA = 'NAFLAK NALASR LTFTUR NASAM TESLA GAPILL'.split()
AA = 'GGI USTHNT USBRD EUPGS HTK SVMDV APOC SCHP LTCLB LTMST EBSTR USLBK USLBKL JUMPJET NAFLAK NASAM HTNK USM1L SVLIQ TTNK'.split()
BIA = {'V': 'MTNK', 'I': 'E1', 'B': 'GAPILL', 'A': 'ZEP'}
G4 = [(u, g) for u in LINH + XE + NHA for g in BIA]; N = len(G4) // 2; X4 = [(u, g) for u in XA for g in BIA]
LO = [(G4[:N], 0, 8, 3), (G4[N:], 0, 8, 3), (X4, 0, 20, 7), (G4[:N], 200, 8, 3), (G4[N:], 200, 8, 3), (X4, 200, 20, 7)]
INI = """[MTNK]
Speed=0
Primary=none
ElitePrimary=none
SelfHealing=no

[E1]
Speed=0
Primary=none
Secondary=none
ElitePrimary=none
EliteSecondary=none

[GAPILL]
Primary=TNullGun
ElitePrimary=TNullGun
CanBeOccupied=no

[SHAD]
Primary=TNullGun
ElitePrimary=TNullGun
Secondary=none
EliteSecondary=none
Strength=300
Passengers=0

[TNullGun]
Damage=1
ROF=60
Range=4
Speed=100
Projectile=InvisibleAll
Warhead=TNullWH

[TNullWH]
Verses=20%,20%,20%,20%,20%,20%,20%,20%,20%,20%,20%

[NAPOWR]
Power=5000

[ZEP]
Primary=TNullGun
ElitePrimary=TNullGun
Strength=600
Speed=4

"""


def lzo(b):                                                           # luong LZO1X chi gom byte tho
    n = len(b); o = bytearray()
    if n <= 238: o.append(17 + n)
    else:
        n -= 18; o.append(0)
        while n > 255: o.append(0); n -= 255
        o.append(n)
    return bytes(o) + b + b'\x11\0\0'


def pack(name, raw):
    o = b''
    for i in range(0, len(raw), 8192): c = raw[i:i + 8192]; z = lzo(c); o += struct.pack('<HH', len(z), len(c)) + z
    t = base64.b64encode(o).decode(); return f'[{name}]\n' + ''.join(f'{k + 1}={t[i:i + 70]}\n' for k, i in enumerate(range(0, len(t), 70))) + '\n'


def flat(W, H, start):
    """map phang, trong, khong lay gi tu map cua game"""
    iso = b''.join(struct.pack('<HHiBBB', (dx + dy + 2) // 2, (dy - dx + 2 * W) // 2, 0, 0, 0, 0) for dy in range(2 * H) for dx in range(dy & 1, 2 * W - 1, 2)) + b'\0' * 4
    m = '[Basic]\nName=Bai ban\nNewINIFormat=4\nMultiplayerOnly=1\nMinPlayer=2\nMaxPlayer=2\nPercent=0\nInitTime=10000\nHomeCell=98\nAltHomeCell=99\nOfficial=no\nEndOfGame=no\nFreeRadar=yes\nSkipScore=yes\nTiberiumGrowthEnabled=no\nIgnoreGlobalAITriggers=yes\n\n'
    m += f'[Map]\nTheater=NEWURBAN\nSize=0,0,{W},{H}\nLocalSize=2,5,{W - 4},{H - 9}\n\n[Header]\nWidth={W}\nHeight={H}\nStartX=2\nStartY=5\nNumberStartingPoints=2\n\n'
    m += '[Lighting]\nAmbient=1\nRed=1\nGreen=1\nBlue=1\nGround=0\nLevel=0\n\n[SpecialFlags]\nTiberiumGrows=no\nFogOfWar=no\nInert=no\n\n[Waypoints]\n'
    m += ''.join(f'{i}={y * 1000 + x}\n' for i, (x, y) in enumerate(start)) + ''.join(f'{i}={start[0][1] * 1000 + start[0][0]}\n' for i in (98, 99)); return m + '\n' + pack('IsoMapPack5', iso)


def build(lo):
    un, inf, st, var = [], [], [], ['DONGHO']
    def tag(n): var.append(n); return f'TG{len(var) - 1:06d}'
    def xe(h, t, x, y, f=0, v=0, g='None', ms='Guard'): un.append(f'{h},{t},256,{x},{y},{f},{ms},{g},{v},-1,0,-1,0,0')
    def linh(h, t, x, y, v=0, g='None', ms='Guard'): inf.append(f'{h},{t},256,{x},{y},0,{ms},0,{g},{v},-1,0,0,0')
    def nha(h, t, x, y, g='None'): st.append(f'{h},{t},256,{x},{y},0,{g},0,0,1,0,0,None,None,None,0,0')
    def dat(t, x, y, v): nha(A, t, x, y) if t in NHA else (linh if t in LINH else xe)(A, t, x, y, v=v)
    if lo < 6:
        L, v, step, kc = LO[lo]; o = [(w + u, w - u) for w in range(66, 154, step) for u in range(-46 if step == 8 else -40, 47, step)]
        for (t, g), (x, y) in zip(L, o):
            dat(t, x, y, v); k = tag(f'{t}_{g}_{v}'); ms = 'Sleep'
            if g == 'I': linh(B, 'E1', x, y - kc, g=k, ms=ms)
            elif g == 'B': nha(B, 'GAPILL', x, y - kc, k)
            else: xe(B, BIA[g], x, y - kc, 128, g=k, ms=ms)
    else:
        for n, (t, v) in enumerate([(t, v) for v in (0, 200) for t in AA if not (v and t in NHA)]):
            u, w = -42 + n % 7 * 14, 70 + n // 7 * 13; dat(t, w + u, w - u, v); xe(B, 'ZEP', w + u, w - u - 6, 128, g=tag(f'{t}_bay_{v}'), ms='Hunt')
    nha(B, 'NACNST', 58, 60)                                          # dich con nha thi tran khong ket thuc
    for i in range(3): nha(A, 'NAPOWR', 151 + i * 3, 160 - i * 3)
    m = flat(110, 110, [(158, 158), (61, 61)])
    for n, r in (('Units', un), ('Infantry', inf), ('Structures', st)): m += f'[{n}]\n' + ''.join(f'{i}={x}\n' for i, x in enumerate(r)) + '\n'
    K = range(len(var)); ten = lambda i: 'dongho' if not i else f'b{i}'
    m += '[Triggers]\n' + ''.join(f'TR{i:06d}=Neutral,<none>,{ten(i)},0,1,1,1,0\n' for i in K) + '\n[Tags]\n' + ''.join(f'TG{i:06d}={0 if i else 2},{ten(i)},TR{i:06d}\n' for i in K)
    m += '\n[Events]\n' + ''.join(f'TR{i:06d}=1,' + ('48,0,0' if i else '13,0,1') + '\n' for i in K)                              # 48 = bia bi ha, 13 = moi giay
    m += '\n[Actions]\n' + ''.join(f'TR{i:06d}=1,' + (f'504,0,{i},0,0,0,0,A' if i else '501,0,0,1,1,0,0,A') + '\n' for i in K)
    return m + '\n[VariableNames]\n' + ''.join(f'{i}={n},0\n' for i, n in enumerate(var)) + '\n' + INI + '[IQ]\n' + ''.join(f'{k}=9\n' for k in 'Production RepairSell SellBack Harvester Aircraft SuperWeapons Scatter AutoCrush'.split())


def expect(D, u, g, elite):
    """giay tinh tay cua tung vu khi: (so phat - 1) x ROF, moi phat trung"""
    r = []; armor, hp = (D['ZEP']['Armor'], 600) if g in ('bay', 'A') else (D[BIA[g]]['Armor'], num(D[BIA[g]]['Strength']))
    for k in ('Primary', 'Secondary', 'Weapon1'):
        w = D.get((D[u].get('Elite' + k) if elite else None) or D[u].get(k) or '')
        if not w: continue
        pr = D.get(w.get('Projectile'), {}); ct = w.get('CanTarget', 'all'); bay = g == 'bay'
        if (pr.get('AA', 'no') if bay else pr.get('AG', 'yes')).lower()[0] == 'n' or ct != 'all' and {'I': 'infantry', 'B': 'buildings'}.get(g, 'units') not in ct: continue
        d = num(w.get('Damage')) * max(1, num(w.get('Burst'), 1)) * damage_factor(D, w.get('Warhead'), armor)
        if d > 0: r.append(round(math.ceil(hp / d) * num(w.get('ROF')) / 15))
    return r


def spawn(game):
    p = os.path.join(game, 'spawn.ini'); s = open(p).read()
    for k, v in (('Side', 5), ('AIPlayers', 1), ('UnitCount', 0), ('Bases', 'no'), ('GameSpeed', 0)): s = re.sub(rf'(?m)^{k}=.*', f'{k}={v}', s)
    open(p, 'w').write(re.sub(r'(\[HouseCountries\]\s*Multi2=)\d+', r'\g<1>8', s))


if __name__ == '__main__':
    if sys.argv[1] == 'map':
        open(os.path.join(sys.argv[2], 'spawnmap.ini'), 'w', encoding='latin1').write(build(int(sys.argv[4]))); spawn(sys.argv[2])
    else:
        D = load(sys.argv[2], os.path.join(ROOT, 'mod', 'rulesmod.ini'))
        for p in sys.argv[3:]:
            q = dict(l.split('=') for l in open(p) if '=' in l); print(f"== {p}: {q.pop('DONGHO').strip()} giay")
            for k, v in q.items(): u, g, r = k.strip().split('_'); print(f"{D[u].get('UIName', u).split(':')[-1]:24} {u:8} {g:4}{'tinh nhue' if r != '0' else 'tan binh':10} do {v.strip():>5}  tinh {expect(D, u, g, r != '0')}")
