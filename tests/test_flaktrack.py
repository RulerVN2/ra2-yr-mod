"""Flak Track: hinh moi, sung may ban dat, flak goc ban may bay; diem ban nam dung dau nong; Nga van khong co xe nay."""
import os, struct, sys, unittest
import numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from veterancy_table import load
from polish_abrams import load as vxl

R, A = (load(os.path.join(ROOT, 'mod', f)) for f in ('rulesmod.ini', 'artmod.ini')); SV = os.path.join(ROOT, 'assets', 'soviet'); U, P = R['HTK'], A['SVFLT']


class FlakTrack(unittest.TestCase):
    def test_only_looks_and_ground_gun_changed(self):
        self.assertLessEqual(set(U), {'Weight', 'Passengers', 'ForbiddenHouses', 'Image', 'DestroyAnim', 'DestroyAnim.Random', 'Primary', 'ElitePrimary', 'EliteAbilities', 'VeteranAbilities'} | {'ROT', 'TurretROT', 'OpportunityFire', 'DamageSmokeOffset', 'DamageSound', 'Strength', 'Armor', 'Cost', 'VeteranAbilities', 'EliteAbilities'}); self.assertEqual((U['Image'], U['ForbiddenHouses']), ('SVFLT', 'Russians'))
        self.assertLessEqual(set(R.get('FlakTrackAAGun', {})), {'Anim', 'Report'}); self.assertEqual(R['FlakTrackAAGunE'], {'Damage': '26'}, 'goc 2 x 20: len cap ma ban may bay khong hon tan binh')

    def test_machine_gun_is_self_defence(self):
        dps = lambda n: int(R[n]['Damage']) / int(R[n]['ROF'])
        for a, b in (('Primary', 'SVMedvedGun'), ('ElitePrimary', 'SVMedvedGunE')): w = R[U[a]]; self.assertTrue(.75 < dps(U[a]) / dps(b) < .95, 'yeu hon Medved'); self.assertLess(float(w['Range']), float(R[b]['Range']) + .01); self.assertTrue(w['Anim'].startswith('MGUN-N,')); self.assertEqual(w['Warhead'], 'SVMedvedWH')

    def test_ai_teams_fit_inside(self):
        self.assertEqual(U['Passengers'], '2'); ai = load(os.path.join(ROOT, 'mod', 'aimod.ini')); ai.pop('AITriggerTypes'); ai.pop('0EC797DC-G'); ai.pop('0EC7C19C-G'); [ai.pop(k) for k in list(ai) if k.startswith(('0F71A', '0F71B')) or k in ('TaskForces', 'TeamTypes')]; self.assertEqual(set(ai), {'0EC245EC-G', '08A2824C-G', '0A42EAEC-G'})
        for k, v in ai.items(): self.assertEqual(v['1'].split(',')[0], U['Passengers'], k)

    def test_files(self):
        for f in ('svflt.vxl', 'svflt.hva', 'svflttur.vxl', 'svflttur.hva', P['CameoPCX'], P['AltCameoPCX'], *(q.lower() + '.shp' for q in U['DestroyAnim'].split(','))): self.assertTrue(os.path.isfile(os.path.join(SV, f)), f)
        for q in U['DestroyAnim'].split(','): self.assertIn(q, A); self.assertIn(q, R['Animations'].values())

    def test_muzzle_and_turret_spot(self):
        import make_flaktrack as M
        self.assertEqual(P['TurretOffset'], '-80', 'nhu ban goc, make_flaktrack.OFF dua vao so nay'); s = lambda t: ','.join(str(round(6.034 * q)) for q in t)
        for k, v in (('Primary', M.MG), ('Secondary', M.tip())):
            for e in ('', 'Elite'): self.assertEqual(P[f'{e}{k}FireFLH'], s(v))
        t, V = vxl(os.path.join(SV, 'svflttur.vxl'))[1][0]; mn, mx = np.array(struct.unpack('<3f', t[64:76])), np.array(struct.unpack('<3f', t[76:88])); q = mn + (np.array(list(V)) + .5) * (mx - mn) / np.array(list(t[88:91])); [self.assertLess(np.linalg.norm(q - np.array(m), axis=1).min(), 2) for m in (M.tip(), M.MG)]


if __name__ == '__main__': unittest.main()
