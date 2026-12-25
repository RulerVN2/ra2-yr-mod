"""Hoa luc tinh nhue so voi luc moi ra lo, theo tung khau sung (docs/VETERANCY.md). Mental Omega: moi don vi dung x1,4.

  python3 tools/elite_gain.py <rulesmd.ini goc>      in khau nao ra ngoai khoang 1,25 den 1,6

He so = sat thuong x so vien / (ROF + thoi gian ca loat), nhan VeteranCombat neu co FIREPOWER. Khong xet do lan va tam ban."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from veterancy_table import abil, load, num
MIN, MAX = 1.25, 1.6
# Sat thuong khong phai suc manh (dieu khien, xoa so, tu no, dung cu), may bay chi co mot luot dan, hoac con cua phe chua lam lai
MIEN = {'Yuri': 'INIT VIRUS YURI YURIPR PTROOP CAOS TELE BSUB'.split(), 'dung cu': 'ENGINEER SENGINEER YENGINEER SPY CLEG EUCHT TERROR DRON SQD IVAN CIVAN DTRUCK SVWHC SVBRN'.split(), 'may bay': 'ORCA BEAG USF22 USF22L SVSPS USTHBD BPLN'.split(), 'con cua ban goc': 'UTNK XCOMET'.split()}
DUNG_CU = {'AssaultBolt', 'RadEruptionWeapon', 'SVLiqField', 'Sapper', 'Flare', 'LTCamoMask', 'MakeupKit', 'EUCHBeamL', 'EUCHBeam', 'HornetCollision', 'LTCamoBomb', 'ASWLauncher', 'CruiseLauncher', 'SVAkulaLauncher', 'SVTumanSmoke', 'SVTumanMine', 'HornetLauncher'}


def nhip(D, w):
    """so khung cho mot loat: ROF tinh tu vien cuoi"""
    s = D[w]; n = int(num(s.get('Burst'), 1)); t = [num(x) for x in s.get('Burst.Delays', '4').split(',')]
    return num(s.get('ROF'), 1) + sum(t[min(i, len(t) - 1)] for i in range(n - 1))


def he_so(D, u):
    s = D[u]; fp = num(D['General']['VeteranCombat']) if 'FIREPOWER' in abil(s, 'VeteranAbilities') | abil(s, 'EliteAbilities') else 1
    q = lambda w: num(D[w].get('Damage')) * max(1, num(D[w].get('Burst'), 1)) / nhip(D, w)
    for k in ('Primary', 'Secondary'):
        a = s.get(k); b = s.get('Elite' + k) or a
        if a in D and D[a].get('AreaFire') == D[a].get('FireOnce') == 'yes' and s.get('DeployFireWeapon') == '1': continue   # chieu bam D cua hero: hieu luc co dinh, khong tang theo cap
        if a in D and b in D and a not in DUNG_CU and num(D[a].get('Damage')) > 0: yield k, a, q(b) * fp / q(a)


def don_vi(D):
    mien = set(sum(MIEN.values(), []))
    for l in ('InfantryTypes', 'VehicleTypes', 'AircraftTypes'):
        for u in dict.fromkeys(D[l].values()):
            if u in D and num(D[u].get('TechLevel'), -1) >= 0 and D[u].get('Owner') and u not in mien: yield u


if __name__ == '__main__':
    R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = load(sys.argv[1], os.path.join(R, 'mod', 'rulesmod.ini')); n = 0
    for u in don_vi(D):
        for k, w, x in he_so(D, u):
            n += 1
            if not MIN <= x <= MAX: print(f"{u:9}{D[u].get('Name', ''):24}{k:10}{w:20}x{x:.2f}")
        if 'SELF_HEAL' not in abil(D[u], 'EliteAbilities') | abil(D[u], 'VeteranAbilities'): print(f'{u:9}khong tu hoi mau')
    print(n, 'khau sung')
