"""Nen vung sang cua nha cho do gat (ban 177, doi chieu Mental Omega: 10% diem sang nhat cua nha mod tu 186 tro len, MO 171).
Diem sang hon NGUONG bi keo ve gan NGUONG va am hon mot chut; mau ruc (do, vang, den xanh), mau phe (16-31) va bong giu nguyen.
Sua tai cho tung byte diem anh cua assets/*/{ng,gg}*.shp nen khung, cach nen va vung cat khong doi. Dau van tay ghi o tools/tone_buildings.json
de chay lai khong bi nen chong; tep vua dung lai bang make_*.py se duoc nen lai tu dau.
Chay: python3 tools/tone_buildings.py <unittem.pal cua game goc>
"""
import glob, hashlib, json, os, struct, sys
import numpy as np

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); SO = os.path.join(ROOT, 'tools', 'tone_buildings.json')
NGUONG, GIU, RUC, AM = 125, .55, 80, (1.03, 1., .94)
NHE = {'ggafhq': .9}                  # nha von da toi (sang trung binh sat san 75-80 cua chuan nha) thi nen nhe hon


def bang(pal, giu=GIU):
    """so mau cu -> so mau moi"""
    lum = pal @ [.3, .59, .11]; ok = np.arange(32, 204); T = np.arange(256, dtype=np.uint8)
    for i in ok:
        c, l = pal[i], lum[i]
        if l <= NGUONG or np.ptp(c) > RUC: continue
        d = pal[ok] - c * (NGUONG + (l - NGUONG) * giu) / l * AM; g = d.mean(1, keepdims=True)
        T[i] = ok[(((d - g) ** 2).sum(1) * 2 + (d ** 2).sum(1)).argmin()]
    return bytes(T)


def to(b, T):
    """tep SHP(TS) -> tep cung kich thuoc, chi doi so mau"""
    b = bytearray(b); n = struct.unpack('<4H', b[:8])[3]; xong = set()
    for i in range(n):
        _, _, cx, cy, comp, _, _, off = struct.unpack('<4H4I', b[8 + 24 * i:32 + 24 * i])
        if not (off and cx and cy) or off in xong: continue            # hai khung co the dung chung du lieu
        xong.add(off)
        if comp != 3: b[off:off + cx * cy] = b[off:off + cx * cy].translate(T); continue
        for _ in range(cy):
            end = off + struct.unpack('<H', b[off:off + 2])[0]; q = off + 2
            while q < end:
                if b[q]: b[q] = T[b[q]]; q += 1
                else: q += 2
            off = end
    return bytes(b)


def files():
    return sorted(f for p in ('ng', 'gg') for f in glob.glob(os.path.join(ROOT, 'assets', '*', p + '*.shp')))


def key(f): return os.path.relpath(f, ROOT).replace(os.sep, '/')


if __name__ == '__main__':
    pal = np.frombuffer(open(sys.argv[1], 'rb').read()[:768], np.uint8).reshape(256, 3).astype(float); pal *= 255 / pal.max(); T = bang(pal); R = {k: bang(pal, v) for k, v in NHE.items()}
    done = json.load(open(SO)) if os.path.exists(SO) else {}; n = 0
    for f in files():
        b = open(f, 'rb').read()
        if done.get(key(f)) == hashlib.sha1(b).hexdigest(): continue
        b = to(b, next((r for k, r in R.items() if os.path.basename(f).startswith(k)), T)); open(f, 'wb').write(b); done[key(f)] = hashlib.sha1(b).hexdigest(); n += 1
    json.dump(done, open(SO, 'w'), indent=0, sort_keys=True); print(n, 'tep da nen,', len(files()) - n, 'tep giu nguyen')
