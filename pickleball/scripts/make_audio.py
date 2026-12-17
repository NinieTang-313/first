"""Synthesise a royalty-free 120 BPM sporty beat + a pickleball 'pop' SFX (48 kHz mono WAV).
usage: python3 make_audio.py <out_dir> <duration_s>"""
import numpy as np, wave, sys, os
SR = 48000
out, DUR = sys.argv[1], float(sys.argv[2])
os.makedirs(out, exist_ok=True)
rng = np.random.default_rng(7)
N = int(SR * DUR)
def t_(d): return np.arange(int(SR * d)) / SR
def add(buf, x, at, g=1.0):
    i = int(at * SR); j = min(len(buf), i + len(x))
    if i < len(buf): buf[i:j] += g * x[: j - i]
def env(d, a=0.002, r=None):
    t = t_(d); e = np.minimum(1, t / a) if a else np.ones_like(t)
    return e * np.exp(-t / (r or d / 4))
def lp(x, k):  # one-pole low-pass, k in (0,1]
    y = np.empty_like(x); s = 0.0
    for i, v in enumerate(x): s += k * (v - s); y[i] = s
    return y
def kick():
    t = t_(0.35); f = 48 + 110 * np.exp(-t / 0.035)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.tanh(2.2 * np.sin(ph) * np.exp(-t / 0.12)) * 0.9
def clap():
    n = rng.standard_normal(int(SR * 0.22)); n = n - lp(n, 0.12)
    e = np.zeros_like(n)
    for k, o in enumerate((0, 0.011, 0.022)): add(e, env(0.2, 0.0005, 0.05 if k == 2 else 0.006), o)
    return n * e * 0.5
def hat(open_=False):
    d = 0.18 if open_ else 0.05
    n = rng.standard_normal(int(SR * d)); n = n - lp(n, 0.5)
    return n * env(d, 0.0005, d / (3 if open_ else 5)) * 0.22
def saw(f, d):
    t = t_(d); return 2 * ((t * f) % 1) - 1
def bass(f, d):
    x = lp(saw(f, d) + 0.5 * np.sign(np.sin(2 * np.pi * f / 2 * t_(d))), 0.06)
    return np.tanh(2 * x) * env(d, 0.004, d * 0.6) * 0.35
def stab(fs, d=0.22):
    x = sum(saw(f, d) + saw(f * 1.006, d) for f in fs) / (2 * len(fs))
    return lp(x, 0.18) * env(d, 0.003, 0.07) * 0.32
def riser(d):
    n = rng.standard_normal(int(SR * d)); t = t_(d)
    y = np.empty_like(n); s = 0.0; ks = 0.02 + 0.5 * (t / d) ** 2
    for i, v in enumerate(n): s += ks[i] * (v - s); y[i] = s
    return y * (t / d) ** 2 * 0.35
mus = np.zeros(N)
BEAT = 0.5; DROP = 1.5
# intro: ticking hats + riser into the drop
for k in range(int(DROP / 0.25)): add(mus, hat(), k * 0.25, 0.7)
add(mus, riser(DROP), 0.0)
# progression Am F C G, one bar (2 s) each
CH = [(110.0, (220, 261.6, 329.6)), (87.3, (174.6, 220, 261.6)), (130.8, (261.6, 329.6, 392)), (98.0, (196, 246.9, 293.7))]
END = DUR - 0.5
t = DROP; b = 0
while t < END - 1e-6:
    root, ch = CH[(b // 4) % 4]
    add(mus, kick(), t)
    if b % 2 == 1: add(mus, clap(), t)
    add(mus, hat(), t + 0.25); add(mus, hat(open_=(b % 4 == 3)), t + 0.25)
    for e8 in (0, 0.25):
        add(mus, bass(root * (2 if (b % 4 == 3 and e8) else 1), 0.24), t + e8)
    if b % 2 == 0: add(mus, stab(ch), t + (0.25 if b % 4 == 2 else 0))
    t += BEAT; b += 1
# final hit
add(mus, kick(), END); add(mus, clap(), END); add(mus, stab((220, 261.6, 329.6, 440), 0.6), END, 1.2)
mus /= np.max(np.abs(mus)) * 1.12
def save(p, x):
    w = wave.open(p, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
save(os.path.join(out, "beat.wav"), mus)
# pickleball 'pop': hollow plastic ball on a hard paddle = sharp click + short resonant knock
d = 0.12; tt = t_(d)
click = rng.standard_normal(len(tt)) * np.exp(-tt / 0.0015)
knock = (np.sin(2 * np.pi * 1150 * tt) + 0.6 * np.sin(2 * np.pi * 1730 * tt) + 0.3 * np.sin(2 * np.pi * 620 * tt)) * np.exp(-tt / 0.018)
pop = 0.5 * click + 0.8 * knock
save(os.path.join(out, "ball_pop.wav"), pop / np.max(np.abs(pop)) * 0.9)
print("ok", DUR)
