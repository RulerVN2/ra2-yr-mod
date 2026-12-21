import os, sys, tempfile, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))
import ra2lint

RULES = """[InfantryTypes]
1=E1
2=BAD
[Countries]
1=Americans
[E1]
Primary=M60
Strength=abc
Prerequisite=GAPILE,NOPE
Owner=Americans,Nowhere
[GAPILE]
[BuildingTypes]
1=GAPILE
[WeaponTypes]
1=M60
[M60]
Projectile=Inv
Warhead=SA
[ProjectileTypes]
1=Inv
[WarheadTypes]
1=SA
"""

class T(unittest.TestCase):
    def run_lint(self, text, art=None):
        d = tempfile.mkdtemp()
        p = os.path.join(d, "rules.ini")
        open(p, "w").write(text)
        return ra2lint.lint(ra2lint.load(p), ra2lint.load(os.path.join(d, "a.ini")) if art else None)

    def test_detects_problems(self):
        msgs = " ".join(m for _, _, _, m in self.run_lint(RULES))
        self.assertIn("BAD", msgs)            # thieu section
        self.assertIn("Strength=abc", msgs)   # khong phai so
        self.assertIn("NOPE", msgs)           # prerequisite sai
        self.assertIn("Nowhere", msgs)        # owner sai

    def test_clean(self):
        ok = "[InfantryTypes]\n1=E1\n[E1]\nStrength=100\n"
        self.assertEqual([p for p in self.run_lint(ok) if p[0] == "ERROR"], [])

    def test_include(self):
        d = tempfile.mkdtemp()
        open(os.path.join(d, "x.ini"), "w").write("[E1]\nCost=5\n")
        open(os.path.join(d, "r.ini"), "w").write("[#include]\n+=x.ini\n[InfantryTypes]\n1=E1\n")
        ini = ra2lint.load(os.path.join(d, "r.ini"))
        self.assertEqual(ini.get("E1", "Cost"), "5")

if __name__ == "__main__":
    unittest.main()
