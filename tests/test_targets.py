"""Moi don vi My danh duoc bo binh, xe va cong trinh, tru ngoai le co chu dich. Quy tac: docs/WORKFLOW.md, muc "Vu khi danh duoc gi"."""
import os, re, sys, unittest
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from veterancy_table import load
R = load(os.path.join(ROOT, 'mod', 'rulesmod.ini'))
AIR_ONLY = {'USLBK', 'USLBKL'}                                          # Linebacker: chi ban may bay
VANILLA = {'SA', 'AP', 'HE', 'SSA', 'Special'}                          # dau dan goc, danh duoc ca ba nhom (Special: Skyhammer phong drone)
GAME_AIR = {'Invisible4', 'AAHeatSeeker'}                                               # dan goc cua game, AG=no
GROUPS = {'infantry': slice(0, 3), 'units': slice(3, 6), 'buildings': slice(6, 9)}
SUPPORT = {'LTReyesRingWH', 'SVBorisStunWH', 'EBOrlovErodeWH', 'EBOrlovSurgeWH', 'EBOrlovSurgeErodeWH', 'EUValenSlowWH', 'EUValenLockWH', 'PAYukinoFreezeWH', 'PAYukinoNovaWH', 'PAFrostTrailWH', 'PAFrostStreakWH', 'PAChillWH', 'PAChillShellWH', 'EURDScanWH', 'USCMAidWH', 'USCMTickWH', 'USCMHealWH', 'EUOverdriveWH', 'EURewindWH', 'USScanWH', 'USMarkWH', 'M1NullWH', 'EUCHBeamWH', 'EUCHBeamLWH', 'EUCHRiftWH', 'EUCHRiftEWH', 'EUCHPulseWH', 'EUCHMendWH', 'EUCHWaveWH', 'SVRhinoStunWH',
           'EBLiqAuraWH', 'LTSmokeWH', 'EUBulwarkTickWH', 'EUBulwarkAuraWH', 'EUBulwarkMendTickWH', 'EUBulwarkMendWH', 'SVSpetsNadeGapWH', 'SVTumanSmokeWH', 'SVTumanMineWH'}      # phong xa quanh Liquidator: chay lien tuc, nguoi choi khong tat duoc nen khong duoc dot quan minh; khoi cua Smoke Bombs khong gay sat thuong that, chi giam hoa luc dich; khoi cua Tuman (Damage=0) va dau dan tha thuy loi cung khong gay sat thuong


def hits(w):
    """nhom muc tieu ma vu khi w tu ban (Verses > 2%)"""
    d = R.get(w)
    if d is None or 'Warhead' not in d: return set(GROUPS)              # vu khi goc cua game, hoac chi doi dan va lua dau nong
    ct = d.get('CanTarget', 'all'); wh = d['Warhead']
    v = [100] * 11 if wh in VANILLA else [int(x.strip().rstrip('%')) for x in R[wh]['Verses'].split(',')]
    return {g for g, s in GROUPS.items() if max(v[s]) > 2 and (ct == 'all' or g in ct)}


class TargetTests(unittest.TestCase):
    units = [u for u, d in R.items() if u.startswith('US') and 'Primary' in d and 'Strength' in d]

    def test_every_unit_hits_everything(self):
        self.assertGreater(len(self.units), 12)
        for u in self.units:
            for keys in (('Primary', 'Secondary'), ('ElitePrimary', 'EliteSecondary')):
                if u in AIR_ONLY: continue
                ws = [R[u].get(k, R[u].get(k.replace('Elite', ''))) for k in keys]
                got = set().union(*(hits(w) for w in ws if w and w.lower() != 'none'))
                self.assertEqual(got, set(GROUPS), (u, ws))

    def test_linebacker_stays_air_only(self):
        for u in AIR_ONLY:
            for k in ('Primary', 'Secondary', 'ElitePrimary', 'EliteSecondary'): p = R[R[u][k]]['Projectile']; self.assertTrue(p in GAME_AIR or R[p]['AG'] == 'no', (u, k, p))

    def test_guns_hurt_neutral_and_own(self):
        """nha dan va phe trung lap la dong minh: chan dong minh thi ban vao khong mat mau"""
        used = {d['Warhead'] for d in R.values() if 'Warhead' in d and 'ROF' in d and float(d.get('Damage', 0)) > 0}
        for w, d in R.items():
            if d.get('Warhead') in used and 'ROF' in d and d['Warhead'] not in SUPPORT: self.assertNotIn('CanTargetHouses', d, w)
        for h in used - SUPPORT: self.assertNotEqual(R.get(h, {}).get('AffectsAllies'), 'no', h)

    def test_ground_fire(self):
        """Ctrl ban xuong dat va vao tuong: sung chinh phai nhan o trong"""
        for u in self.units:
            ct = R.get(R[u]['Primary'], {}).get('CanTarget', 'all'); self.assertTrue(ct == 'all' or 'empty' in ct, (u, ct))

    def test_warheads_registered(self):
        """Ares doc SW.Warhead truoc khi gap muc dau dan, nen dau dan phai co trong [Warheads]"""
        s = open(os.path.join(ROOT, 'mod', 'rulesmod.ini'), encoding='utf-8').read()
        reg = {x for b in re.findall(r'(?ms)^\[Warheads\]\n(.*?)^\[', s) for x in re.findall(r'(?m)^\+=(\S+)', b)}
        need = {d[k] for d in R.values() for k in ('Warhead', 'SW.Warhead') if d.get(k) in R and 'Verses' in R[d[k]]}
        self.assertEqual(need - reg - {'SA', 'AP', 'HE', 'RHINAPE', 'GRIZAPE', 'UltraAP', 'UltraAPE', 'Electric', 'Shock', 'HollowPoint', 'FlakTWH', 'Smashing', 'GUARDWH', 'HARVWH', 'GattWH', 'ARTYHE', 'APSplash'}, set())    # may dau dan sau la cua game, da dang ky san


if __name__ == '__main__': unittest.main()
