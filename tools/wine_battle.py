"""Dung tran thu cho tools/run_in_wine.sh: ghi spawn.ini + spawnmap.ini vao thu muc game.

Dung:  python3 tools/wine_battle.py <game> <map goc> <spawn goc> <nuoc minh> <nuoc dich> "<quan>" [--elite] [--powers] [--target HP]
  map goc    map nhieu nguoi choi co san cua game (khong dua vao repo), can [Waypoints] 0
  quan       ID cach nhau dau cach; "+ID" la cong trinh, "@ID" la bo binh, con lai la xe
             vi du: "EBBGT LTJAG @SVLIQ +NAPOWR +EBNHRT"
  --powers   moi support power cua mod san sang ngay, nha dien cho 2000
So thu tu nuoc: 0 My, 1 Pacific, 3 Chau Au, 5 Eastern Bastion, 7 Latin Union, 8 Nga, 9 Yuri.
Moi xe/linh co mot bia Grizzly khong sung dung truoc mat. Dich phai con quan, neu khong tran ket thuc ngay."""
import argparse, os, re, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); A, B = '<Player @ A>', '<Player @ B>'


def read(p): return open(p, encoding='latin1').read().rstrip() + '\n\n'


def spawn(s, me, foe):
    for k, v in (('Side', me), ('AIPlayers', 1), ('UnitCount', 0), ('Bases', 'no')): s = re.sub(r'(?m)^%s=.*' % k, f'{k}={v}', s)
    return re.sub(r'(\[HouseCountries\]\s*Multi2=)\d+', r'\g<1>%s' % foe, s)


def battle(base, army, elite=False, powers=False, target=3000):
    n = int(re.search(r'(?ms)^\[Waypoints\].*?^0=(\d+)', base).group(1)); y0, x0 = divmod(n, 1000); y0 -= 5
    un, inf, st = [], [], []; k = b = 0; vet = 200 if elite else 0
    for t in army.split():
        if t[0] == '+':                                                                         # cong trinh: hai hang phia tren man hinh
            u, v = b % 4 * 4 - 10, b // 4 * 3 - 7; b += 1; up = 'USDROP' if t == '+AMRADR' else 'None'
            st.append(f'{A},{t[1:]},256,{x0 + u + v},{y0 - u + v},0,None,0,0,1,{int(up != "None")},0,{up},None,None,1,0'); continue
        c, r = k % 4, k // 4; x, y = x0 + c * 3 - 5 + r * 3, y0 - (c * 3 - 5) + r * 3 - 3; k += 1
        if t[0] == '@': inf.append(f'{A},{t[1:]},256,{x},{y},0,Guard,0,None,{vet},-1,0,1,0')
        else: un.append(f'{A},{t},256,{x},{y},0,Guard,None,{vet},-1,0,-1,1,0')
        un.append(f'{B},MTNK,256,{x + 1},{y - 2},128,Guard,None,0,-1,0,-1,1,0')
    if not k: un.append(f'{B},MTNK,256,{x0 + 6},{y0 + 6},128,Guard,None,0,-1,0,-1,1,0')
    o = base
    for name, rows in (('Units', un), ('Infantry', inf), ('Structures', st)):
        if rows: o += f'[{name}]\n' + ''.join(f'{i}={r}\n' for i, r in enumerate(rows)) + '\n'
    o += f'[MTNK]\nStrength={target}\nSpeed=0\nPrimary=none\nElitePrimary=none\nSelfHealing=no\n\n'
    if powers:
        tx = read(os.path.join(ROOT, 'mod', 'rulesmod.ini')); ids = re.findall(r'(?m)^\+=(\w+)', re.search(r'(?ms)^\[SuperWeaponTypes\]\s*$(.*?)(?=^\[)', tx).group(1))
        o += '[NAPOWR]\nPower=2000\n\n[GAPOWR]\nPower=2000\n\n' + ''.join(f'[{i}]\nSW.InitialReady=yes\n\n' for i in ids)
    return o


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for a in ('game', 'map', 'spawn', 'me', 'foe', 'army'): p.add_argument(a)
    p.add_argument('--elite', action='store_true'); p.add_argument('--powers', action='store_true'); p.add_argument('--target', type=int, default=3000)
    a = p.parse_args(); m = battle(read(a.map), a.army, a.elite, a.powers, a.target); s = spawn(read(a.spawn), a.me, a.foe)
    open(os.path.join(a.game, 'spawnmap.ini'), 'w', encoding='latin1').write(m); open(os.path.join(a.game, 'spawn.ini'), 'w', encoding='latin1').write(s)
    print(f'{a.army}: {len(m)} byte map')
