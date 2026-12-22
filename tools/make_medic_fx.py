"""Nhip hoi mau cua Combat Medic: 30 khung trong suot. Hoat anh nay la dong ho (art Damage.Delay + Weapon=USCMTick),
nen phai co file du 30 khung; xoa file hoac bo Animation= thi Medic het hoi mau. USCMSND dung chung file de phat tieng.
Chay: python3 tools/make_medic_fx.py <thu_muc_ra>
"""
import struct, sys

N, W, H = 30, 64, 64
if __name__ == '__main__':
    # moi khung la 1 diem anh mau 0 (trong suot): co du lieu that, khong dua vao cach game xu ly khung rong
    head = struct.pack('<4H', 0, W, H, N); at = 8 + 24 * N; rec = b''.join(struct.pack('<4HB3x4x4xI', W // 2, H // 2, 1, 1, 0, at + 8 * k) for k in range(N))
    open(sys.argv[1] + '/uscmfx.shp', 'wb').write(head + rec + bytes(8 * N))
