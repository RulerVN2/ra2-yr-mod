"""Combat Medic: chuoi hoi mau phai chay duoc theo cach Phobos 0.4.0.2 xu ly hieu ung gan san tren don vi."""
import os
import sys
import unittest

ROOT = os.path.join(os.path.dirname(__file__), '..')
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import veterancy_table as T  # noqa: E402

R = T.load(os.path.join(ROOT, 'mod', 'rulesmod.ini'))
A = T.load(os.path.join(ROOT, 'mod', 'artmod.ini'))


class CombatMedic(unittest.TestCase):
    def test_self_attached_effects_never_rely_on_expire(self):
        """Hieu ung gan san voi Delays >= 0 (mac dinh 0) duoc lam moi chu khong het han, nen ExpireWeapon khong bao gio phat."""
        for u, s in R.items():
            for ae in filter(None, s.get('AttachEffect.AttachTypes', '').split(',')):
                if 'Locomotor' in s and 'expire' in R[ae].get('ExpireWeapon.TriggerOn', 'expire'):
                    self.assertTrue('ExpireWeapon' not in R[ae] or int(s.get('AttachEffect.Delays', 0)) < 0, (u, ae))

    def test_chain(self):
        fx = A[R[R['USCMED']['AttachEffect.AttachTypes']]['Animation']]
        self.assertGreaterEqual(float(fx['Damage']), 1)
        self.assertEqual(int(fx['Damage.Delay']) * 900 // int(fx['Rate']), 30)           # khung hinh giua hai lan hoi
        self.assertEqual(int(fx['LoopEnd']) % int(fx['Damage.Delay']), 0)
        tick = R[R[fx['Weapon']]['Warhead']]
        self.assertEqual((tick['CellSpread'], tick['EffectsRequireVerses']), ('0', 'no'))  # chi len chinh Medic
        self.assertEqual(set(tick['Verses'].split(',')), {'0%'})                           # khong tru mau
        aid = R[R[tick['AttachEffect.AttachTypes']]['ExpireWeapon']]
        self.assertLess(int(aid['Damage']), 0)
        wh = R[aid['Warhead']]
        self.assertEqual((wh['ApplyModifiersOnNegativeDamage'], wh['AffectsEnemies']), ('yes', 'no'))
        self.assertEqual(wh['Verses'].split(','), ['100%'] * 3 + ['0%'] * 8)               # chi giap bo binh

    def test_beam_only_for_the_wounded(self):
        """tia do kieu MO: nguoi bi thuong -> USCMCare -> USCMLink -> tia ve Medic"""
        wh = R['USCMAidWH']; self.assertLess(float(wh['Crit.AffectBelowPercent'][:-1]), 100); self.assertEqual(wh['Crit.Chance'], '100%')
        self.assertEqual(R['USCMED']['ImmuneToCrit'], 'yes')                               # Medic khong tu chieu tia vao minh
        care = R[R[wh['Crit.Warhead']]['AttachEffect.AttachTypes']]; p = R[R[care['ExpireWeapon']]['Projectile']]
        self.assertEqual((p['Splits'], p['Cluster'], p['Splits.UseWeaponTargeting'], p['RetargetSelf']), ('yes', '1', 'yes', 'no'))
        self.assertGreater(float(p['Splits.TargetingDistance']), float(wh['CellSpread']))  # luon tim thay Medic vua chua
        b = R[p['AirburstWeapon']]; self.assertEqual((b['IsRadBeam'], b['Damage'], b['CanTargetHouses']), ('yes', '0', 'team'))
        self.assertEqual(b['AttachEffect.RequiredTypes'], R['USCMED']['AttachEffect.AttachTypes'])
        self.assertNotIn('0%', R[b['Warhead']]['Verses'].split(','))                       # Verses 0% thi bi loai khi chon dich

    def test_pulse_is_invisible_but_present(self):
        b = open(os.path.join(ROOT, 'assets', 'usa_t2', 'uscmfx.shp'), 'rb').read(); n = int.from_bytes(b[6:8], 'little')
        self.assertEqual(n, int(A['USCMFX']['LoopEnd'])); self.assertFalse(any(b[8 + 24 * n:]))      # du khung de dem nhip, khong ve gi

    def test_shoots_back(self):
        """trung binh sat thuong hai vu khi am thi game coi la linh chua va khong tu ban dich"""
        u = R['USCMED']; self.assertNotIn('Secondary', u); self.assertGreater(int(R[u['Primary']]['Damage']), 0)

    def test_heals_from_ifv(self):
        k = int(R['USCMED']['IFVMode']) + 1; self.assertLessEqual(k, 17)                   # IFV goc chi co 17 o vu khi
        for v in ('USBRD', 'FV', 'EUBST', 'PATNG'): w = R[R[v]['Weapon%d' % k]]; self.assertLess(int(w['Damage']), 0); self.assertEqual(R[w['Warhead']]['AffectsEnemies'], 'no')

    def test_pistol_is_weak_and_defensive(self):
        w, m4 = R['USCM9'], R['USM4']
        self.assertLess(int(w['Damage']) / int(w['ROF']), .5 * int(m4['Damage']) / int(m4['ROF']))
        wh = R[w['Warhead']]; self.assertLessEqual(max(int(v[:-1]) for v in wh['Verses'].split(',')[3:9]), 30)
        for a in ('light', 'medium', 'heavy', 'wood', 'steel', 'concrete'): self.assertEqual(wh[f'Versus.{a}.PassiveAcquire'], 'no')   # chi ban xe, nha khi duoc ra lenh


if __name__ == '__main__':
    unittest.main()
