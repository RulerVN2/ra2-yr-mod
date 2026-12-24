#!/usr/bin/env python3
"""Thang sat thuong: moi don vi gay bao nhieu sat thuong moi giay len tung loai muc tieu, va tren moi 1000$.

  python3 tools/damage_ladder.py --rules <rulesmd.ini goc> [--overlay mod/rulesmod.ini] [--units HTNK,USAPCH]

Lay vu khi mat dat manh nhat cho tung cot. Khong tinh: bang dan, vet lan, phan nhay sang muc tieu ben, may bay, xe tha drone, bom tu huy. Xem docs/ARMOR.md.
"""
import argparse, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ttk_table import dps
from veterancy_table import load, num

COLS = dict(linh='flak', nhe='light', vua='medium', nang='heavy', nha='concrete', phongthu='defense')
UNITS = 'E1 E2 USRNGR FLAKT GGI USTHNT SHK SVVOLT SVFLMT SVBRAND DESO SVLIQ USPTRO EUPRT SVBMB USMTR USHMV EURDT EBSVG EBSTR LTMST LTCLB LTVUL LTVUM HTK SVMDV FV USBRD YTNK USROBO USROBOL MTNK HTNK USBDG LTNK TNKD MGTK USM1 TTNK APOC SREF SVMRZ USAPCH SCHP EUPGS EULNC EUBST PAMIZ PATNG PAZEP PABFR'


def ground(D, u):
    return [w for w in (D[u].get(k) for k in ('Primary', 'Secondary', 'Weapon1')) if w in D and D.get(D[w].get('Projectile'), {}).get('AG', 'yes').lower() not in ('no', 'false')]


def ladder(D, u): return {c: max((dps(D, w, a) for w in ground(D, u)), default=0) for c, a in COLS.items()}


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument('--rules', required=True); ap.add_argument('--overlay'); ap.add_argument('--units', default=UNITS.replace(' ', ',')); a = ap.parse_args()
    D = load(*[p for p in (a.rules, a.overlay) if p])
    print('| Don vi | Gia | Mau | ' + ' | '.join(COLS) + ' | linh/1000$ | vua/1000$ |\n|---|' + '---|' * (len(COLS) + 4))
    for u in a.units.split(','):
        L = ladder(D, u); c = num(D[u]['Cost']) / 1000; print(f"| {D[u].get('Name', u)} | {D[u]['Cost']} | {D[u]['Strength']} | " + ' | '.join(f'{v:.0f}' for v in L.values()) + f" | {L['linh'] / c:.0f} | {L['vua'] / c:.0f} |")
