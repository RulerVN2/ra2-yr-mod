"""Nuclear Drone (hinh dan EBDRN) cua Eastern Bastion, tac tu dau, khong dung khoi cua game goc hay cua mod nao:
may bay tu sat canh tam giac, dau dan hat nhan phat sang o mui, hai canh dung, canh quat day phia sau.
Don vi do la don vi game, f huong ra truoc, +y la ben trai. Dua qua tools/blender/to_khoi.py roi moi chep vao assets/.
Chay: python3 tools/make_nuclear_drone.py <normals.json> <thu_muc_ra>
"""
import json, sys
import numpy as np
from make_linebacker import I, grid, painter
from make_bradley import emit
from make_apocalypse import paint
from make_strazh import kinh, rad

def drone():
    """tam o giua than, vi game dat goc hinh dan vao vi tri vien dan"""
    f, y, z = p = grid(21, 24, 19, -5, 10); a = abs(y); C = np.zeros(f.shape, np.uint8); put = painter(C)
    # canh tam giac, mep truoc sam, dau canh mau phe
    lead = 13 - (a - 2.6) * 1.12; q = (a < 17.4) & (f < lead) & (f > -13 + np.clip(a - 9, 0, 9) * .16) & (abs(z - .2) < .85); put(q, 92); put(q & (z > .4), 90); put(q & (f > lead - 1.4), 57); put(q & (a > 11.6) & (f < lead - 1.4), 20); put(q & (abs(a - 11.4) < .4), 57); put(q & (f < -10.4 + np.clip(a - 9, 0, 9) * .16), 94)
    # than tron, mui la dau dan phat sang
    R = I(f, [-15, -11, 9, 14, 21, 23.4], [2.2, 3.1, 3.3, 3.1, 1.7, .4]); d = np.hypot(y, z - .6); q = (d < R) & (f > -15) & (f < 23.4); put(q, 91); put(q & (z > 2.4), 88); put(q & (z < -1), 95); put(q & (abs(f + 4) < .45), 57); put(q & (f > 1) & (f < 5), 21)
    q = (d < R) & (f > 12.4); kinh(put, q, z - .6, 2.8); put(q & (abs((f - 12.4) % 3.4 - .4) < .5), 57); rad(put, (d < R) & (z > 2.2) & (f < 0), f + 7.4, y, 2.2)
    # hai canh dung va canh quat day
    q = (abs(a - 11.4) < .7) & (f > -14.6) & (f < -5.4 - np.clip(z, 0, 9) * .7) & (z > -2) & (z < 7.6); put(q, 94); put(q & (z > 3.4), 20)
    c = np.hypot(y, z - .6); put((f < -14.6) & (f > -17) & (c < 1.7), 57); put((f < -16) & (f > -17.6) & (c < 5) & (abs(z - .6) < .8), 60)
    return paint(C), (f, y), -5.

if __name__ == '__main__':
    nj, out = sys.argv[1:3]; emit(out, np.array(json.load(open(nj))['nn']), 'ebdrn', *drone())
