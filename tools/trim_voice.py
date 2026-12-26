"""Don bo giong noi cho don vi: cat khoang lang dau va cuoi cau de xe tra loi ngay khi bam, vuot mep cho khoi tach. Khong dung vao do to va chat giong.
Moc Mental Omega (22 cau cua Abrams): tieng noi bat dau trong 0 den 40 ms; do to trung binh -14,7 dB.
Chay: python3 tools/trim_voice.py <thu_muc_wav_goc> assets/sound
"""
import glob, os, sys, wave
import numpy as np

def trim(x, sr, lead=.012, tail=.05):
    """lead, tail: khoang giu lai truoc va sau doan co tieng (muc -42 dB so voi dinh, cua so 5 ms)"""
    n = sr // 200; e = np.sqrt((x[:len(x) // n * n].reshape(-1, n)**2).mean(1)); k = np.nonzero(e > e.max() * 10**(-42 / 20))[0]
    x = x[max(0, k[0] * n - int(lead * sr)):min(len(x), (k[-1] + 1) * n + int(tail * sr))].copy(); a, b = int(.004 * sr), int(.02 * sr); x[:a] *= np.linspace(0, 1, a); x[-b:] *= np.linspace(1, 0, b); return x

if __name__ == '__main__':
    for p in sorted(glob.glob(sys.argv[1] + '/*.wav')):
        with wave.open(p) as w: assert (w.getnchannels(), w.getsampwidth(), w.getframerate()) == (1, 2, 22050), p; x = np.frombuffer(w.readframes(w.getnframes()), '<i2') / 32768.
        y = trim(x, 22050)
        with wave.open(os.path.join(sys.argv[2], os.path.basename(p)), 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(22050); w.writeframes((y * 32768).round().clip(-32768, 32767).astype('<i2').tobytes())
        print(os.path.basename(p), f'{len(x) / 22050:.2f} -> {len(y) / 22050:.2f} giay')
