"""Hai loi chi lo ra khi chay game that (ban 124): gia tri CanTarget sai chu va vu khi cua hinh dong chua dang ky.
Danh sach gia tri lay tu Phobos 0.4.0.2, src/Utilities/TemplateDef.h."""
import os, re, sys, unittest
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from veterancy_table import load
R = load(os.path.join(ROOT, 'mod', 'rulesmod.ini')); A = load(os.path.join(ROOT, 'mod', 'artmod.ini'))
TARGET = {'land', 'water', 'empty', 'infantry', 'units', 'buildings', 'aircraft', 'all', 'none'}
KEYS = {'CanTarget', 'LaunchSW.CanTarget', 'AttachEffect.CanTarget', 'ExtraWarheads.CanTarget'}


def listed(section):
    """ten dang ky bang += trong mot danh sach"""
    s = open(os.path.join(ROOT, 'mod', 'rulesmod.ini'), encoding='latin1').read()
    return set(re.findall(r'(?m)^\+=\s*(\w+)', ''.join(re.findall(r'(?ms)^\[%s\]\s*$(.*?)(?=^\[|\Z)' % section, s))))


class IniValueTests(unittest.TestCase):
    def test_can_target_words(self):
        n = 0
        for name, d in R.items():
            for k in KEYS & set(d):
                n += 1; bad = {x.strip().lower() for x in d[k].split(',')} - TARGET
                self.assertFalse(bad, f'[{name}] {k}={d[k]}: Phobos bo qua ca dong, vu khi se nham moi thu')
        self.assertGreater(n, 20)

    def test_animation_weapons_registered(self):
        """art doc truoc khi co vu khi: khong nam trong [WeaponTypes] va khong ai cam thi hinh dong dau tien mat vu khi"""
        reg = listed('WeaponTypes'); used = {d['Weapon'] for d in A.values() if 'Weapon' in d}
        held = {v for d in R.values() for k, v in d.items() if k in ('Primary', 'Secondary', 'ElitePrimary', 'EliteSecondary', 'DeathWeapon', 'DeployFireWeapon') or re.match(r'(Elite)?Weapon\d+$', k)}
        self.assertIn('ROWreckFlash', used); self.assertFalse(used - reg - held)


if __name__ == '__main__': unittest.main()
