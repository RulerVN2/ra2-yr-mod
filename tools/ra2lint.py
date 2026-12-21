#!/usr/bin/env python3
"""ra2lint - kiem tra tinh bo INI cua mod Yuri's Revenge (Ares/Phobos).

Chi dung thu vien chuan. Khong chay game. Bat cac loi du lieu hay gay crash.

Vi du:
  python3 tools/ra2lint.py --rules base/rulesmd.ini --art base/artmd.ini \
      --overlay-rules mod/rulesmod.ini --overlay-art mod/artmod.ini
"""
import argparse
import os
import re
import sys
from collections import OrderedDict

TYPE_LISTS = ["InfantryTypes", "VehicleTypes", "AircraftTypes", "BuildingTypes"]
ALL_LISTS = TYPE_LISTS + ["SuperWeaponTypes", "WarheadTypes", "WeaponTypes", "ProjectileTypes"]
UNIT_WEAPON_KEYS = ["Primary", "Secondary", "ElitePrimary", "EliteSecondary",
                    "OccupyWeapon", "EliteOccupyWeapon"]
NUMERIC_KEYS = ["Strength", "Cost", "Speed", "Sight", "TechLevel", "Points"]
BUILTIN_PREREQ = {"POWER", "FACTORY", "BARRACKS", "RADAR", "TECH", "PROC"}
NUM_RE = re.compile(r"^-?\d+(\.\d+)?%?$")


class Ini:
    def __init__(self):
        self.sections = OrderedDict()   # UPPER -> (name, OrderedDict key->value, list of '+=' values)
        self.problems = []

    def section(self, name):
        k = name.upper()
        if k not in self.sections:
            self.sections[k] = (name, OrderedDict(), [])
        return self.sections[k]

    def get(self, sec, key, default=None):
        s = self.sections.get(sec.upper())
        if not s:
            return default
        for k, v in s[1].items():
            if k.upper() == key.upper():
                return v
        return default

    def has(self, sec):
        return sec.upper() in self.sections

    def keys(self, sec):
        s = self.sections.get(sec.upper())
        return list(s[1].items()) if s else []

    def appended(self, sec):
        s = self.sections.get(sec.upper())
        return list(s[2]) if s else []


def read_text(path):
    raw = open(path, "rb").read()
    for enc in ("utf-8-sig", "gbk", "latin-1"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            continue
    return raw.decode("latin-1", "replace")


def load(path, ini=None, _stack=None):
    """Doc mot INI, xu ly [#include] += (Ares/Phobos) theo thu muc cua file."""
    ini = ini or Ini()
    _stack = _stack or []
    if path in _stack:
        ini.problems.append(("ERROR", path, 0, "include vong lap"))
        return ini
    if not os.path.isfile(path):
        ini.problems.append(("ERROR", path, 0, "khong tim thay file"))
        return ini
    cur = None
    seen_in_file = set()
    includes = []
    for no, line in enumerate(read_text(path).splitlines(), 1):
        line = line.split(";")[0].strip()
        if not line:
            continue
        m = re.match(r"^\[(.+?)\]", line)
        if m:
            name = m.group(1).strip()
            cur = name
            if name.upper() != "#INCLUDE":
                if name.upper() in seen_in_file:
                    ini.problems.append(("WARN", path, no, "section [%s] bi lap trong cung file" % name))
                seen_in_file.add(name.upper())
                ini.section(name)
            continue
        if cur is None:
            continue
        if line.startswith("+="):
            val = line[2:].strip()
            if cur.upper() == "#INCLUDE":
                includes.append((no, val))
            else:
                ini.section(cur)[2].append(val)
            continue
        if "=" in line and cur.upper() != "#INCLUDE":
            k, v = line.split("=", 1)
            ini.section(cur)[1][k.strip()] = v.strip()
    base = os.path.dirname(path)
    for no, inc in includes:
        target = os.path.join(base, inc)
        if not os.path.isfile(target):
            ini.problems.append(("ERROR", path, no, "include khong ton tai: %s" % inc))
        else:
            load(target, ini, _stack + [path])
    return ini


def type_ids(ini, listname):
    ids = [v for _, v in ini.keys(listname) if v]
    ids += ini.appended(listname)
    return ids


def lint(rules, art=None, ai=None):
    out = list(rules.problems) + (list(art.problems) if art else [])

    def err(msg, level="ERROR"):
        out.append((level, "rules", 0, msg))

    all_ids = set()
    for lst in TYPE_LISTS:
        ids = type_ids(rules, lst)
        seen = set()
        for i in ids:
            if i.upper() in seen:
                err("[%s] co ID bi lap: %s" % (lst, i))
            seen.add(i.upper())
            if not rules.has(i):
                err("[%s] liet ke %s nhung khong co section [%s]" % (lst, i, i))
            all_ids.add(i.upper())
            if art is not None and not art.has(i) and rules.get(i, "Image") is None:
                err("%s co trong rules nhung khong co muc trong art (neu dung Image= thi bo qua)" % i, "WARN")

    # Game chap nhan vu khi/dan/dau dan co section du khong duoc liet ke trong danh sach
    weapons = {w.upper() for w in type_ids(rules, "WeaponTypes")}
    warheads = {w.upper() for w in type_ids(rules, "WarheadTypes")}
    projs = {w.upper() for w in type_ids(rules, "ProjectileTypes")}
    weapons |= {k for k in rules.sections} | {"NONE"}
    warheads |= {k for k in rules.sections}
    projs |= {k for k in rules.sections}
    generic = {k.upper() for k, _ in rules.keys("GenericPrerequisites")}
    countries = {c.upper() for c in type_ids(rules, "Countries")}

    for lst in TYPE_LISTS:
        for i in type_ids(rules, lst):
            if not rules.has(i):
                continue
            for key in UNIT_WEAPON_KEYS:
                w = rules.get(i, key)
                if w and weapons and w.upper() not in weapons:
                    err("%s: %s=%s khong co trong [WeaponTypes]" % (i, key, w))
            n = 1
            while rules.get(i, "Weapon%d" % n) is not None:
                w = rules.get(i, "Weapon%d" % n)
                if weapons and w.upper() not in weapons:
                    err("%s: Weapon%d=%s khong co trong [WeaponTypes]" % (i, n, w))
                n += 1
            pre = rules.get(i, "Prerequisite")
            if pre:
                for p in [x.strip() for x in pre.split(",") if x.strip()]:
                    pu = p.upper()
                    if pu not in all_ids and pu not in generic and pu not in BUILTIN_PREREQ:
                        err("%s: Prerequisite=%s khong ton tai (khong phai cong trinh hay GenericPrerequisites)" % (i, p))
            own = rules.get(i, "Owner")
            if own and countries:
                for c in [x.strip() for x in own.split(",") if x.strip()]:
                    if c.upper() not in countries:
                        err("%s: Owner=%s khong co trong [Countries]" % (i, c), "WARN")
            for key in NUMERIC_KEYS:
                v = rules.get(i, key)
                if v is not None and not NUM_RE.match(v):
                    err("%s: %s=%s khong phai so" % (i, key, v))

    for w in type_ids(rules, "WeaponTypes"):
        if not rules.has(w):
            err("[WeaponTypes] liet ke %s nhung khong co section" % w)
            continue
        p = rules.get(w, "Projectile")
        h = rules.get(w, "Warhead")
        if p is None:
            err("vu khi %s thieu Projectile=" % w)
        elif projs and p.upper() not in projs:
            err("vu khi %s: Projectile=%s khong co trong [Projectiles]/[ProjectileTypes]" % (w, p))
        if h is None:
            err("vu khi %s thieu Warhead=" % w)
        elif warheads and h.upper() not in warheads:
            err("vu khi %s: Warhead=%s khong co trong [Warheads]" % (w, h))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rules", required=True)
    ap.add_argument("--art")
    ap.add_argument("--overlay-rules", action="append", default=[])
    ap.add_argument("--overlay-art", action="append", default=[])
    ap.add_argument("--strict", action="store_true", help="coi WARN la loi")
    a = ap.parse_args(argv)
    rules = load(a.rules)
    for o in a.overlay_rules:
        load(o, rules)
    art = None
    if a.art:
        art = load(a.art)
        for o in a.overlay_art:
            load(o, art)
    problems = lint(rules, art)
    errs = warns = 0
    for lv, f, no, msg in problems:
        print("%s: %s" % (lv, msg) if not no else "%s: %s:%d %s" % (lv, f, no, msg))
        errs += lv == "ERROR"
        warns += lv == "WARN"
    print("-- %d loi, %d canh bao" % (errs, warns))
    return 1 if errs or (a.strict and warns) else 0


if __name__ == "__main__":
    sys.exit(main())
