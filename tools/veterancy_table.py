#!/usr/bin/env python3
"""Bang can bang len cap: can diet bao nhieu dich, va manh len bao nhieu lan.

  python3 tools/veterancy_table.py --rules <rulesmd.ini goc> --overlay mod/rulesmod.ini [--foe HTNK] [--all]

Cong thuc cua game: kinh nghiem += gia dich / (gia ban than x VeteranRatio); du 1 la cuu binh, du 2 la tinh nhue.
Dich la cuu binh tinh gap doi, tinh nhue tinh gap ba.
"Suc manh" = ben bi x hoa luc so voi luc moi ra lo (giap, sat thuong, toc do ban, vu khi tinh nhue).
"""
import argparse, math, re


def load(*paths):
    out = {}
    for p in paths:
        text = open(p, encoding='latin1').read().replace('\r', '')
        for m in re.finditer(r'(?ms)^\[([^\]\n]+)\][^\n]*\n(.*?)(?=^\[|\Z)', text):
            sec = out.setdefault(m[1], {})
            for line in m[2].split('\n'):
                line = line.split(';')[0]
                if '=' in line:
                    k, v = line.split('=', 1)
                    k = k.strip()
                    sec['+%d' % len(sec) if k == '+' else k] = v.strip()
    return out


def num(v, d=0.0):
    try:
        return float(v)
    except (TypeError, ValueError):
        return d


def yes(v, default=True):
    return default if not v else v.lower()[0] in 'yt1'


def abil(s, key):
    return {x.strip().upper() for x in s.get(key, '').split(',') if x.strip()}


def dps(D, name, armor):
    w = D.get(name or '')
    if not w or yes(D.get(w.get('Warhead', ''), {}).get('MindControl'), False):
        return 0.0
    verses = [x.strip().rstrip('%') for x in D.get(w.get('Warhead', ''), {}).get('Verses', '100').split(',')] + ['100'] * 11
    return num(w.get('Damage')) * max(1, num(w.get('Burst'), 1)) / max(1, num(w.get('ROF'), 1)) * 15 * num(verses[armor], 100) / 100


def weapon_gain(D, s):
    """Vu khi tinh nhue manh gap may lan vu khi thuong (do tren loai giap hop nhat: linh hoac tang)."""
    best = max((dps(D, s.get(p), a), a, p) for p in ('Primary', 'Secondary') for a in (0, 5))
    if not best[0]:
        return 1.0
    return dps(D, s.get('Elite' + best[2]) or s.get(best[2]), best[1]) / best[0]


def power(D, u, aircraft=False):
    s, g = D[u], D['General']
    vet = abil(s, 'VeteranAbilities')
    elite = vet | abil(s, 'EliteAbilities')

    def mul(a):
        m = num(g['VeteranArmor']) if 'STRONGER' in a else 1
        m *= num(g['VeteranCombat']) if 'FIREPOWER' in a else 1
        return m / (num(g['VeteranROF']) if 'ROF' in a and not aircraft else 1)
    return mul(vet), mul(elite) * weapon_gain(D, s)


def units(D):
    for kind in ('InfantryTypes', 'VehicleTypes', 'AircraftTypes'):
        for u in dict.fromkeys(D.get(kind, {}).values()):
            s = D.get(u, {})
            if yes(s.get('Trainable')) and num(s.get('Cost')) > 0 and abil(s, 'VeteranAbilities') \
                    and (num(s.get('TechLevel'), -1) > 0 or u.startswith('US')) and not yes(s.get('Spawned'), False):
                yield u, kind == 'AircraftTypes'


def kills(D, u, foe):
    return math.ceil(num(D[u]['Cost']) * num(D['General']['VeteranRatio']) / num(D[foe]['Cost']) - 1e-9)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--rules', required=True)
    ap.add_argument('--overlay')
    ap.add_argument('--foe', default='HTNK,E2')
    ap.add_argument('--all', action='store_true', help='moi don vi, mac dinh chi don vi US*')
    a = ap.parse_args()
    D = load(*[p for p in (a.rules, a.overlay) if p])
    foes = a.foe.split(',')
    print('| Don vi | Gia | ' + ' | '.join('Diet %s: cuu binh / tinh nhue' % D[f].get('Name', f) for f in foes) + ' | Suc manh cuu binh | Suc manh tinh nhue |')
    print('|---|---|' + '---|' * (len(foes) + 2))
    for u, air in units(D):
        if a.all or u.startswith('US'):
            v, e = power(D, u, air)
            half = lambda f: math.ceil(2 * num(D[u]['Cost']) * num(D['General']['VeteranRatio']) / num(D[f]['Cost']) - 1e-9)
            print('| %s (`%s`) | %s | %s | x%.2f | x%.2f |' % (D[u].get('Name', u), u, D[u]['Cost'], ' | '.join('%d / %d' % (kills(D, u, f), half(f)) for f in foes), v, e))
