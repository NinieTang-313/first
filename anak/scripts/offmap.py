"""offset map: for windows of A, find best global offset in B (t_b - t_a)."""
import sys, wave, numpy as np
from scipy.signal import fftconvolve, resample_poly
def load(p, sr=4000):
    w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32)
    return resample_poly(a, 1, w.getframerate() // sr)
sr=4000; a,b=load(sys.argv[1]),load(sys.argv[2]); step=float(sys.argv[3]) if len(sys.argv)>3 else 20
t=0
while t+10 < len(a)/sr:
    A=a[int(t*sr):int((t+10)*sr)]
    if np.std(A)<1: t+=step; continue
    c=fftconvolve(b, A[::-1], mode="valid"); i=np.argmax(np.abs(c))
    q=np.abs(c[i])/ (np.sqrt(np.sum(A**2)*np.sum(b[i:i+len(A)]**2))+1e-9)
    print(f"t_a={t:6.1f}  off={i/sr - t:+9.3f}  corr={q:.2f}")
    t+=step
