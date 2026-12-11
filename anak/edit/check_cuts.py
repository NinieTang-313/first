"""For every audio piece, show loudness right at the cut points and the nearest quiet point."""
import sys, os, wave, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from edl import BEATS
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = {}
def db(src, t, win=0.04):
    if src not in A:
        w = wave.open(f"{ROOT}/work/audio/{src}.wav"); A[src] = (np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768, w.getframerate())
    a, sr = A[src]; x = a[max(0, int((t - win / 2) * sr)):int((t + win / 2) * sr)]
    return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
def quiet(src, t, d):
    ts = np.arange(t - 0.25, t + 0.25, 0.01); v = [db(src, x) for x in ts]
    # floor = 15th pct of the surroundings
    return ts[int(np.argmin(v))], min(v)
for b in BEATS:
    if b.get("ambient"): continue
    for src, t0, t1 in b["a"]:
        for side, t in (("in", t0), ("out", t1)):
            v = db(src, t); qt, qv = quiet(src, t, 0)
            flag = "  <-- LOUD" if v > qv + 12 and v > -35 else ""
            print(f"{b['id']:8s} {src} {side:3s} {t:7.2f}: {v:6.1f} dB   quietest {qt:7.2f} ({qv:6.1f}){flag}")
