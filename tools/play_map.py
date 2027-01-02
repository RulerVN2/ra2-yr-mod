"""Choi thu mot ban do (vd map vua luu tu trinh ve) trong game that qua Wine, chup anh.

    python3 tools/play_map.py <tep .map> <thu muc game da san sang cho tools/run_in_wine.sh> <thu muc anh> [giay=70]

Thu muc game can co mod (ban dev cua pack_mod chep vao), CnCNet-Spawner. Ghi de spawn.ini va spawnmap.ini trong do.
Nguoi choi 1 o diem 0, mot may o diem 1.
"""
import os, shutil, subprocess, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
SPAWN = dict(Name='Tester', Scenario='spawnmap.ini', UIMapName='Test', UIGameMode='Battle', GameMode=1, Side=0, Color=2, Credits=10000,
             GameSpeed=1, TechLevel=10, UnitCount=5, AIPlayers=1, AIDifficulty=1, Seed=1857, Bases='Yes', ShortGame='No',
             Superweapons='Yes', MCVRedeploy='Yes', Crates='No', SkipScoreScreen='Yes', IsSinglePlayer='No', Host='Yes', Port=0)


def spawn_ini():
    return '[Settings]\r\n' + ''.join(f'{k}={v}\r\n' for k, v in SPAWN.items()) + \
        '\r\n[HouseCountries]\r\nMulti2=6\r\n\r\n[HouseColors]\r\nMulti2=1\r\n\r\n[HouseHandicaps]\r\nMulti2=1\r\n\r\n' \
        '[SpawnLocations]\r\nMulti1=0\r\nMulti2=1\r\n'


def main(argv):
    ban_do, game, anh = argv[:3]; giay = argv[3] if len(argv) > 3 else '70'
    shutil.copy(ban_do, os.path.join(game, 'spawnmap.ini'))
    open(os.path.join(game, 'spawn.ini'), 'wb').write(spawn_ini().encode('ascii'))
    sys.exit(subprocess.call(['bash', os.path.join(ROOT, 'tools', 'run_in_wine.sh'), game, anh, giay, '10']))


if __name__ == '__main__': main(sys.argv[1:])
