"""Bang nhip giao tranh: moi vu khi can bao nhieu giay de ha moi muc tieu. Tinh ca lop giap con ([ArmorTypes], Versus.<giap> cua Ares).

  python3 tools/ttk_table.py --rules <rulesmd.ini goc> --overlay mod/rulesmod.ini [--guns HTNK,USTHNT] [--targets HTNK,FV,E1]

Gia thiet: moi phat deu trung, ban lien tuc, chua len cap, khong tinh sat thuong lan.
"""
import argparse, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from veterancy_table import load, num

BASE = 'none flak plate light medium heavy wood steel concrete special_1 special_2'.split()


def pct(s): return num(s.strip().rstrip('%')) / 100


def damage_factor(D, warhead, armor):
    """He so sat thuong cua dau dan len mot lop giap. Lop con khong co Versus rieng thi chep o Verses cua lop goc."""
    H = {k.lower(): v for k, v in D.get(warhead, {}).items()}; T = {k.lower(): v for k, v in D.get('ArmorTypes', {}).items()}; a = (armor or 'none').lower()
    while True:
        if 'versus.' + a in H: return pct(H['versus.' + a])
        if a in BASE:
            v = [pct(x) for x in H.get('verses', '').split(',') if x.strip()]; i = BASE.index(a); return v[i] if i < len(v) else 1.
        if a not in T: raise KeyError(f'giap {armor} chua khai trong [ArmorTypes]')
        a = T[a].strip().lower()
        if a.endswith('%'): return pct(a)


def dps(D, weapon, armor):
    w = D.get(weapon or '')
    return num(w.get('Damage')) * max(1, num(w.get('Burst'), 1)) * 15 / max(1, num(w.get('ROF'), 60)) * damage_factor(D, w.get('Warhead'), armor) if w else 0.


def gun(D, u): return D[u].get('Primary') or D[u].get('Weapon1')


def seconds(D, weapon, target):
    d = dps(D, weapon, D[target].get('Armor')); return num(D[target]['Strength']) / d if d > 0 else None


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument('--rules', required=True); ap.add_argument('--overlay')
    ap.add_argument('--guns', default='HTNK,USBDG,USM1,APOC,TTNK,HTK,USTHNT,E1'); ap.add_argument('--targets', default='HTNK,USM1,APOC,HTK,FV,SREF,V3,HARV,E1,SHK,TESLA'); a = ap.parse_args()
    D = load(*[p for p in (a.rules, a.overlay) if p]); T = a.targets.split(',')
    print('| | ' + ' | '.join(T) + ' |\n|---|' + '---|' * len(T))
    for u in a.guns.split(','): print(f'| {u} | ' + ' | '.join('-' if s is None else f'{s:.0f}' for s in (seconds(D, gun(D, u), t) for t in T)) + ' |')
