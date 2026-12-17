"""Synthesise the subtle SFX set for the Benjamin video (48 kHz mono wav)."""
import numpy as np, wave, sys, os
SR = 48000; D = sys.argv[1]; os.makedirs(D, exist_ok=True); rng = np.random.default_rng(7)
def save(n, x):
    x = x / (np.abs(x).max() + 1e-9) * 0.8
    w = wave.open(f"{D}/{n}.wav", "w"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((x * 32767).astype(np.int16).tobytes()); w.close()
t = lambda d: np.arange(int(d * SR)) / SR
def lp(x, a):  # one-pole low-pass
    y = np.zeros_like(x); s = 0
    for i, v in enumerate(x): s += a * (v - s); y[i] = s
    return y
# bubble pop: quick upward pitch blip
tt = t(0.12); f = 380 + 900 * (tt / 0.12) ** 0.6
save("b_pop", np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 38))
# passport stamp: soft low thump + short paper slap
tt = t(0.25); th = np.sin(2 * np.pi * (95 - 40 * tt / 0.25) * tt) * np.exp(-tt * 22)
slap = lp(rng.standard_normal(len(tt)), 0.25) * np.exp(-tt * 70)
save("b_stamp", th + 0.6 * slap)
# camera shutter: two clicks
tt = t(0.16); x = np.zeros(len(tt))
for o in (0.0, 0.075):
    i = int(o * SR); n = int(0.025 * SR); c = rng.standard_normal(n) * np.exp(-np.arange(n) / SR * 260)
    x[i:i + n] += c - lp(c, 0.12)
save("b_shutter", x)
# plane whoosh: band-moving filtered noise swell
tt = t(0.9); nz = rng.standard_normal(len(tt)); a = 0.02 + 0.22 * np.sin(np.pi * tt / 0.9) ** 2
y = np.zeros_like(nz); s = 0
for i, v in enumerate(nz): s += a[i] * (v - s); y[i] = s
save("b_whoosh", (y - lp(y, 0.01)) * np.sin(np.pi * tt / 0.9) ** 1.5)
# chime: two soft bell notes
tt = t(1.4); x = np.zeros(len(tt))
for o, fr in ((0.0, 1318.5), (0.14, 1975.5)):
    i = int(o * SR); u = tt[: len(tt) - i]
    x[i:] += (np.sin(2 * np.pi * fr * u) + 0.3 * np.sin(2 * np.pi * fr * 2.01 * u)) * np.exp(-u * 4.5)
save("b_chime", x)
# sparkle: short high glints
tt = t(0.6); x = np.zeros(len(tt))
for k, fr in enumerate((2637, 3136, 3520, 4186)):
    i = int(k * 0.07 * SR); u = tt[: len(tt) - i]; x[i:] += np.sin(2 * np.pi * fr * u) * np.exp(-u * 14)
save("b_sparkle", x)
print(sorted(os.listdir(D)))
