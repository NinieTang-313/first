"""Synthesise small, soft SFX (no samples needed): pop, whoosh, sparkle. 48k mono 16-bit."""
import os, wave, numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SR = 48000; rng = np.random.default_rng(7)
def save(name, x):
    x = x / (np.max(np.abs(x)) + 1e-9) * 0.7
    w = wave.open(f"{ROOT}/hf/assets/sfx/{name}.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((x * 32767).astype(np.int16).tobytes()); w.close()
t = lambda d: np.arange(int(SR * d)) / SR
# pop: quick pitch-dropping blip (bubble)
tt = t(0.11); f = 950 * np.exp(-tt * 14) + 420
pop = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 38) * np.minimum(1, tt * 900)
save("pop", pop)
# whoosh: band-limited noise with a swell, short and airy
tt = t(0.42); n = rng.standard_normal(len(tt))
spec = np.fft.rfft(n); fr = np.fft.rfftfreq(len(n), 1 / SR)
spec *= np.exp(-((fr - 1800) / 1400) ** 2); n = np.fft.irfft(spec, len(n))
env = np.sin(np.pi * np.clip(tt / 0.42, 0, 1)) ** 2.2
save("whoosh", n * env)
# sparkle: a few high bell pings
tt = t(0.7); sp = np.zeros_like(tt)
for k, (fq, d0) in enumerate([(2637, 0.0), (3136, 0.07), (3951, 0.14), (5274, 0.22)]):
    m = tt >= d0; u = tt[m] - d0
    sp[m] += np.sin(2 * np.pi * fq * u) * np.exp(-u * 9) * (0.9 - 0.12 * k)
save("sparkle", sp)
print("sfx ok")
