import sys, wave, numpy as np
from scipy.signal import fftconvolve, resample_poly
def load(p, sr=8000):
    w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32)
    return resample_poly(a, 1, w.getframerate() // sr)
sr=8000
a, b = load(sys.argv[1]), load(sys.argv[2]); off=float(sys.argv[3])
for t in [float(x) for x in sys.argv[4].split(",")]:
    A = a[int(t*sr):int((t+20)*sr)]; tb=t+off
    B = b[int((tb-1)*sr):int((tb+21)*sr)]
    c = fftconvolve(B, A[::-1], mode="valid"); lag=np.argmax(np.abs(c))/sr-1
    print(f"t_a={t:6.1f} residual {lag*1000:+.1f} ms")
