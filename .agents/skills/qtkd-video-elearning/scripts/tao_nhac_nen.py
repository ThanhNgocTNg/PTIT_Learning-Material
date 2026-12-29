#!/usr/bin/env python3
"""Tạo nhạc nền nhẹ (piano mềm + nền dây, không trống) bằng tổng hợp âm thanh, không có bản quyền bên thứ ba.
python tao_nhac_nen.py <ra.wav>"""
import sys, wave, numpy as np
SR, BPM = 48000, 72; beat = 60 / BPM; bars = 16; n = int(bars * 4 * beat * SR); buf = np.zeros((n + 6 * SR, 2)); rng = np.random.default_rng(7)
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def add(t, s, pan): i = int(t * SR); s = s[:len(buf) - i]; buf[i:i + len(s), 0] += s * np.cos((pan + 1) * np.pi / 4); buf[i:i + len(s), 1] += s * np.sin((pan + 1) * np.pi / 4)
def piano(m, v, d=3.2): t = np.arange(int(d * SR)) / SR; f = hz(m); return v * sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t * (1.1 + .9 * k)) for k, a in ((1, 1), (2, .32), (3, .1), (4, .04))) * np.minimum(1, t / .012) * np.minimum(1, (d - t) / .3)
def pad(m, v, d): t = np.arange(int(d * SR)) / SR; f = hz(m); e = np.minimum(1, t / 1.6) * np.minimum(1, (d - t) / 1.6); return v * e * (np.sin(2 * np.pi * f * t) + np.sin(2 * np.pi * f * 1.0025 * t) + .2 * np.sin(4 * np.pi * f * t))
CH = [(48, 55, 60, 64, 71), (45, 52, 57, 60, 67), (41, 53, 57, 60, 64), (43, 50, 55, 59, 64), (40, 52, 55, 59, 67), (45, 52, 57, 60, 64), (41, 53, 57, 60, 67), (43, 50, 55, 60, 62)]
for b in range(bars):
    c = CH[b % 8]; t0 = b * 4 * beat
    for k, m in enumerate(c[1:4]): add(t0, pad(m, .035, 4 * beat + 1.4), (-.5, 0, .5)[k])
    add(t0, piano(c[0], .16, 4), 0)
    pat = [(0, 1), (1, 3), (2, 4), (3, 2)] if b % 2 == 0 else [(0, 1), (1, 3), (1.5, 2), (2.5, 4)]
    for k, j in pat: add(t0 + k * beat + rng.uniform(0, .015), piano(c[j] + 12 * (j > 1), .13 + rng.uniform(-.02, .02)), .3 if j % 2 else -.3)
tail = buf[n:]; buf = buf[:n]; buf[:len(tail)] += tail  # gập đuôi về đầu để lặp liền mạch
for d, g in ((.031, .22), (.067, .16), (.113, .11)): buf += g * np.roll(buf[:, ::-1], int(d * SR), 0)
buf *= .7 / np.abs(buf).max()
with wave.open(sys.argv[1], 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((buf * 32767).astype('<i2').tobytes())
print(f'{n / SR:.1f} giây')
