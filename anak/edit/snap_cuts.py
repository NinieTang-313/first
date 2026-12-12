"""Snap each cut to the quietest 10ms within a window that only ever extends the piece (never clips a word).
Rewrites the numbers in edl.py in place and prints the changes."""
import sys, os, re, wave, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from edl import BEATS
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = {}
def env(src):
    if src not in A:
        w = wave.open(f"{ROOT}/work/audio/{src}.wav"); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
        sr = w.getframerate(); hop = sr // 100
        A[src] = 20 * np.log10(np.sqrt(np.convolve(a ** 2, np.ones(hop * 3) / (hop * 3), "same")[::hop]) + 1e-9)
    return A[src]
def snap(src, t, side, reach=0.3):
    e = env(src); i = int(round(t * 100))
    lo, hi = (i - int(reach * 100), i + 3) if side == "in" else (i - 3, i + int(reach * 100))
    lo = max(lo, 0); hi = min(hi, len(e))
    j = lo + int(np.argmin(e[lo:hi])); return round(j / 100, 2)
txt = open(f"{ROOT}/edit/edl.py").read()
DONE = set(sys.argv[1].split(",")) if len(sys.argv) > 1 else set()   # beats already snapped / hand-set
for b in BEATS:
    if b.get("ambient") or b["id"] in DONE: continue
    for src, t0, t1 in b["a"]:
        if (src, t0, t1) == ("v01", 267.62, 272.69): continue
        n0, n1 = snap(src, t0, "in"), snap(src, t1, "out")
        if b["id"] == "end": n1 = t1          # "Whoa" follows immediately: keep the hand-set end
        old = f'("{src}", {t0:.2f}, {t1:.2f})'; new = f'("{src}", {n0:.2f}, {n1:.2f})'
        assert txt.count(old) == 1, old
        txt = txt.replace(old, new)
        if old != new: print(b["id"], old, "->", new)
open(f"{ROOT}/edit/edl.py", "w").write(txt)
