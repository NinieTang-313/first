"""Synthesise the pickleball short's subtle SFX set (new, not the Elenour set): air, bloop, tap, tick, glint."""
import numpy as np, wave, sys, os
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True); SR = 48000
rng = np.random.default_rng(7)
def save(name, x):
    x = x / (np.abs(x).max() + 1e-9) * 0.7
    y = (np.stack([x, x], 1) * 32767).astype(np.int16)
    w = wave.open(f"{OUT}/{name}.wav", "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(y.tobytes()); w.close()
def t(d): return np.arange(int(SR * d)) / SR
def lp(x, a):  # one-pole low-pass
    y = np.zeros_like(x); s = 0.0
    for i, v in enumerate(x): s += a * (v - s); y[i] = s
    return y
# air: soft filtered-noise swell, like a paddle swing passing the mic
d = t(0.42); n = rng.standard_normal(len(d)); env = np.sin(np.pi * np.clip(d / 0.42, 0, 1)) ** 2
air = lp(n, 0.05) * env; air = air - lp(air, 0.004); save("pb_air", air)
# bloop: rounded sine drop, ball landing on a dot
d = t(0.16); f = 520 * np.exp(-d * 9) + 240; ph = 2 * np.pi * np.cumsum(f) / SR
save("pb_bloop", np.sin(ph) * np.exp(-d * 28) * (1 - np.exp(-d * 900)))
# tap: dry wooden knock for chapter chips
d = t(0.09); k = np.sin(2 * np.pi * 1180 * d) * np.exp(-d * 75) + 0.5 * np.sin(2 * np.pi * 2350 * d) * np.exp(-d * 110)
save("pb_tap", k + 0.15 * rng.standard_normal(len(d)) * np.exp(-d * 400))
# tick: tiny mechanical flip for scoreboard digits
d = t(0.04); save("pb_tick", (rng.standard_normal(len(d)) * np.exp(-d * 260)) - lp(rng.standard_normal(len(d)) * np.exp(-d * 260), 0.2))
# glint: two soft bell partials for the laugh payoff / end card
d = t(0.9); g = sum(a * np.sin(2 * np.pi * f * d) * np.exp(-d * k) for f, a, k in [(1568, 1, 6), (2093, .6, 7), (3136, .25, 9)])
save("pb_glint", g * (1 - np.exp(-d * 300)))
print("ok")
