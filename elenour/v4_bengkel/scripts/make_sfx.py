"""Synthesise the v4 SFX set (soft, no music): paper swish, pen scribble, soft tap, glass ding, pluck, rise."""
import numpy as np, wave, sys, os
SR = 48000
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
rng = np.random.default_rng(7)
def save(name, x):
    x = x / (np.abs(x).max() + 1e-9) * 0.7
    fade = int(0.004 * SR); x[:fade] *= np.linspace(0, 1, fade); x[-fade:] *= np.linspace(1, 0, fade)
    w = wave.open(f"{out}/{name}.wav", "w"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((x * 32767).astype(np.int16).tobytes()); w.close()
def bp(x, lo, hi):  # FFT band-pass
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X[(f < lo) | (f > hi)] = 0; return np.fft.irfft(X, len(x))
t = lambda d: np.arange(int(d * SR)) / SR
# paper swish: band-passed noise with a moving centre and a soft envelope
d = 0.42; n = rng.standard_normal(len(t(d)))
env = np.sin(np.pi * np.clip(t(d) / d, 0, 1)) ** 1.6
save("v4_swish", bp(n, 900, 7000) * env * (0.4 + 0.6 * np.linspace(0, 1, len(n))))
# pen scribble: short noisy strokes
d = 0.55; n = bp(rng.standard_normal(len(t(d))), 2500, 9000)
strokes = 0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 9 * t(d))) * np.abs(np.sin(2 * np.pi * 9 * t(d))) ** .3
save("v4_scribble", n * strokes * np.exp(-t(d) * 1.5))
# soft tap (wooden click)
d = 0.09; tt = t(d)
save("v4_tap", (np.sin(2 * np.pi * 1450 * tt) * 0.6 + bp(rng.standard_normal(len(tt)), 1500, 5000) * 0.4) * np.exp(-tt * 70))
# glass ding (inharmonic partials)
d = 1.1; tt = t(d)
save("v4_ding", sum(a * np.sin(2 * np.pi * f * tt) * np.exp(-tt * k) for f, a, k in [(1760, 1, 4), (2640, .45, 6), (4410, .25, 9), (5920, .12, 12)]))
# pluck (soft marimba-like pop for stickers)
d = 0.25; tt = t(d)
save("v4_pluck", (np.sin(2 * np.pi * 880 * tt) + .35 * np.sin(2 * np.pi * 1760 * tt)) * np.exp(-tt * 22) * (1 - np.exp(-tt * 900)))
# soft rise into the hook
d = 0.7; tt = t(d)
save("v4_rise", bp(rng.standard_normal(len(tt)), 600, 6000) * (tt / d) ** 2.2 * np.exp(-((tt - d) * 30) ** 2 * 0) )
print(sorted(os.listdir(out)))
