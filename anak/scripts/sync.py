"""Find time offset between two recordings of the same moment by audio cross-correlation.
usage: sync.py a.wav b.wav  -> prints t_b = t_a + offset"""
import sys, wave, numpy as np
from scipy.signal import fftconvolve, resample_poly
def load(p, sr=4000):
    w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32)
    a = resample_poly(a, 1, w.getframerate() // sr)
    # onset-ish envelope makes it robust to different mics
    a = a / (np.std(a) + 1e-9)
    return a
a, b = load(sys.argv[1]), load(sys.argv[2])
sr = 4000
c = fftconvolve(b, a[::-1], mode="full")
lag = np.argmax(np.abs(c)) - (len(a) - 1)
pk = np.sort(np.abs(c))[::-1]
print(f"{sys.argv[1]} -> {sys.argv[2]}: t_b = t_a + {lag/sr:.3f}s  (peak ratio {pk[0]/np.median(np.abs(c)):.1f})")
