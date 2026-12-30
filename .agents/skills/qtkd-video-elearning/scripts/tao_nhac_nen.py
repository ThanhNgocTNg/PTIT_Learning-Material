#!/usr/bin/env python3
"""Tạo nhạc nền tươi trẻ, nhẹ (ukulele, chuông gõ, bass, vỗ tay, lắc nhịp) bằng tổng hợp âm thanh, không có bản quyền bên thứ ba.
python tao_nhac_nen.py <ra.wav>"""
import sys, wave, numpy as np
SR, BPM = 48000, 112; beat = 60 / BPM; BARS = 32; n = int(BARS * 4 * beat * SR); buf = np.zeros((n + 3 * SR, 2)); rng = np.random.default_rng(11)
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
T = lambda d: np.arange(int(d * SR)) / SR
def add(t, s, pan=0., g=1.):
    i = int(max(0, t) * SR); s = s[:len(buf) - i] * g; buf[i:i + len(s), 0] += s * np.cos((pan + 1) * np.pi / 4); buf[i:i + len(s), 1] += s * np.sin((pan + 1) * np.pi / 4)
_c = {}
def gay(m, d=.9, sang=.5):  # dây gảy Karplus-Strong
    k = (m, d, sang)
    if k not in _c:
        P = SR / hz(m); N = int(P); x = rng.uniform(-1, 1, N); x = np.convolve(np.r_[x, x[:6]], np.ones(5) / 5, 'same')[:N]; L = int(d * SR); y = np.zeros(L); y[:N] = x; de = .994
        for a in range(N, L, N):  # xử lý theo từng chu kỳ
            p = y[a - N:a]; q = de * (sang * p + (1 - sang) * np.r_[y[a - N - 1] if a > N else 0, p[:-1]]); e = min(N, L - a); y[a:a + e] = q[:e]
        y = np.interp(np.arange(L) * (N + sang) / P, np.arange(L), y)  # chỉnh đúng cao độ
        _c[k] = y * np.minimum(1, (d - T(d)[:L]) / .1) / np.abs(y).max()
    return _c[k]
def chuong(m, d=1.1): t = T(d); f = hz(m); return (np.sin(2 * np.pi * f * t) + .35 * np.sin(2 * np.pi * 3.98 * f * t) * np.exp(-t * 14)) * np.exp(-t * 5) * np.minimum(1, t / .002)
def bass(m, d): t = T(d); f = hz(m); return (np.sin(2 * np.pi * f * t) + .3 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 3) * np.minimum(1, t / .008) * np.minimum(1, (d - t) / .04)
def on(d, k): x = rng.standard_normal(int(d * SR)); return (x - np.convolve(x, np.ones(k) / k, 'same')) 
def vo(): t = T(.16); return on(.16, 14) * (np.exp(-t * 38) + .5 * np.exp(-np.abs(t - .012) * 160))
def lac(): t = T(.07); return on(.07, 3) * np.exp(-t * 60) * np.minimum(1, t / .008)
def trong(): t = T(.24); f = 52 + 70 * np.exp(-t * 34); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 15)
# C  G  Am  F  |  C  G  F  G   (giọng trưởng, sáng)
HA = [([60, 64, 67, 72], 36), ([59, 62, 67, 71], 43), ([60, 64, 69, 72], 45), ([60, 65, 69, 72], 41), ([60, 64, 67, 72], 36), ([59, 62, 67, 71], 43), ([60, 65, 69, 72], 41), ([59, 62, 67, 74], 43)]
G1 = [(0, 79), (.5, 76), (1.5, 79), (2, 84), (3, 83)]; G2 = [(0, 83), (.5, 79), (1.5, 74), (2.5, 79)]; G3 = [(0, 81), (.5, 84), (1.5, 81), (2, 76), (3, 79)]; G4 = [(0, 77), (.5, 81), (1.5, 84), (2.5, 81)]; G5 = [(0, 79), (1, 83), (1.5, 86), (2.5, 83)]
GD = [G1, G2, G3, G4, G1, G2, G4, G5]
for b in range(BARS):
    c, r = HA[b % 8]; t0 = b * 4 * beat; ph = b // 8  # 4 đoạn 8 ô: thêm bớt nhạc cụ để không đều đều
    for k, xuong in [(0, 1), (1, 1), (1.5, 0), (2.5, 0), (3, 1), (3.5, 0)]:  # quạt ukulele
        for j, m in enumerate(c if xuong else c[::-1]): add(t0 + k * beat + j * .011 + rng.uniform(0, .004), gay(m + 0, .7), (-.35, -.1, .1, .35)[j], .19 if k in (0, 3) else .135)
    for k, d in [(0, 1.2), (1.5, .5), (2, 1.), (3.5, .45)]: add(t0 + k * beat, bass(r + (7 if k == 3.5 else 0), d * beat), 0, .13)
    if ph in (1, 3) or b % 8 >= 6:
        for k, m in GD[b % 8]: add(t0 + k * beat, chuong(m), .25, .1)
    if ph != 2 or b % 8 >= 4:
        for k in (0, 2, 2.5): add(t0 + k * beat, trong(), 0, .13 if k != 2.5 else .07)
    for k in (1, 3): add(t0 + k * beat + rng.uniform(0, .006), vo(), .1, .10)
    for k in range(8): add(t0 + k * beat / 2, lac(), -.4, .05 if k % 2 else .028)
tail = buf[n:]; buf = buf[:n]; buf[:len(tail)] += tail  # gập đuôi về đầu để lặp liền mạch
for d, g in ((.023, .14), (.047, .09)): buf += g * np.roll(buf[:, ::-1], int(d * SR), 0)
buf = np.tanh(buf / np.abs(buf).max() * 1.4) * .75
with wave.open(sys.argv[1], 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((buf * 32767).astype('<i2').tobytes())
print(f'{n / SR:.1f} giây, {BPM} BPM')
