"""Nang cap doi loai xe (Laser Tech Center...): nguoi choi doi ngay, may tinh doi khi vao tam ban, neu khong doi quan cua may ket mai (docs/AUTO_TEST.md)."""
import os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
import make_ai_teams as M

R = M.read(os.path.join(M.ROOT, 'mod', 'rulesmod.ini')); AI = M.read(M.AIMOD)
def pairs(d): return sorted((v, d[k[:-4] + 'To']) for k, v in d.items() if re.fullmatch(r'Convert\d*\.From', k))
SW = [k for k, d in R.items() if d.get('SW.AutoFire') == 'yes' and pairs(d)]


class AiUpgrades(unittest.TestCase):
    def test_every_upgrade_has_a_player_and_an_ai_half(self):
        self.assertEqual(len(SW), 5)
        for sw in SW:
            self.assertEqual(R[sw]['SW.AllowAI'].split()[0], 'no', sw); b = next(d for d in R.values() if sw in (d.get('SuperWeapon', '') + ',' + d.get('SuperWeapons', '')).split(','))
            ai = next(x for x in b['SuperWeapons'].split(',') if x.endswith('AISW')); d = R[ai]; self.assertIn(ai, R['SuperWeaponTypes'].values()); self.assertEqual((d['SW.AllowPlayer'], d['SW.AutoFire'], d['SW.RequiredHouses']), ('no', 'yes', R[sw]['SW.RequiredHouses']))
            mark = R[R[d['Detonate.Weapon']]['Warhead']]; ae = R[mark['AttachEffect.AttachTypes']]; conv = R[R[ae['ExpireWeapon']]['Warhead']]
            self.assertEqual(pairs(conv), pairs(R[sw])); self.assertEqual(sorted(mark['DetonateOnAllMapObjects.AffectTypes'].split(',')), [a for a, _ in pairs(R[sw])])
            self.assertEqual((ae['DiscardOn'], ae['ExpireWeapon.TriggerOn']), ('inrange', 'discard')); self.assertGreater(int(ae['Duration']), float(d['RechargeTime']) * 900)

    def test_ai_teams_never_ask_for_the_upgraded_type(self):
        up = {b for sw in SW for _, b in pairs(R[sw])}
        for t in AI.values(): self.assertFalse(up & {v.split(',')[1] for k, v in t.items() if k.isdigit() and v.count(',') == 1})


if __name__ == '__main__':
    unittest.main()
