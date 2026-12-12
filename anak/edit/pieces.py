"""Turn the EDL's sentence-level pieces into the final audio pieces.
- every cut lands in real silence (never on a dip inside a word): the edge is moved outward to the nearest silent stretch
- long pauses inside a piece (>= 0.9 s) are shortened to ~0.45 s by cutting in the middle of the silence
Ambient beats and edges listed in KEEP are left as they are."""
import glob, json, os, wave
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOP = 0.02
_env = {}

def env(src):
    if src not in _env:
        w = wave.open(f"{ROOT}/work/audio/{src}.wav")
        a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
        sr = w.getframerate(); h = int(sr * HOP)
        n = len(a) // h
        _env[src] = 20 * np.log10(np.sqrt(np.mean(a[:n * h].reshape(n, h) ** 2, axis=1)) + 1e-9)
    return _env[src]

def threshold(src, t0, t1):
    e = env(src)[int(t0 / HOP):int(t1 / HOP)]
    speech, floor = np.percentile(e, 90), np.percentile(e, 8)
    return max(floor + 6, speech - 24)

def silent_runs(src, t0, t1, thr, min_len):
    e = env(src); i0, i1 = max(0, int(t0 / HOP)), min(len(e), int(t1 / HOP))
    s = e[i0:i1] < thr; runs, k = [], 0
    while k < len(s):
        if s[k]:
            j = k
            while j < len(s) and s[j]: j += 1
            if (j - k) * HOP >= min_len: runs.append(((i0 + k) * HOP, (i0 + j) * HOP))
            k = j
        else: k += 1
    return runs

def snap_edge(src, t, side, thr, reach=0.6):
    """move an edge outward (earlier for 'in', later for 'out') into a silent stretch of >= 80 ms"""
    if side == "in":
        runs = [r for r in silent_runs(src, t - reach, t + 0.1, thr, 0.08) if r[0] <= t + 0.04]
        return (min(runs[-1][1], t + 0.04) - 0.03, True) if runs else (t, False)
    runs = [r for r in silent_runs(src, t - 0.1, t + reach, thr, 0.08) if r[1] >= t - 0.04]
    return (max(runs[0][0], t - 0.04) + 0.04, True) if runs else (t, False)

_words = {}
def word_starts(src):
    """word start times from every transcript of this source (long-file pass + window passes)"""
    if src not in _words:
        ws = []
        p = f"{ROOT}/work/tx2/{src}.json"
        if os.path.exists(p): ws += [w["s"] for sg in json.load(open(p))["segments"] for w in sg["words"]]
        for f in glob.glob(f"{ROOT}/work/txw/{src}_*.json"):
            ws += [w["s"] for w in json.load(open(f)) if w.get("p", 1) > 0.3]
        _words[src] = np.array(sorted(ws))
    return _words[src]

def expand(beat, keep=()):
    out, warn = [], []
    amb = beat.get("ambient")
    for pi, (src, t0, t1) in enumerate(beat["a"]):
        if amb:
            out.append((pi, src, t0, t1)); continue
        thr = threshold(src, t0, t1)
        a, ok0 = (t0, True) if (beat["id"], pi, "in") in keep else snap_edge(src, t0, "in", thr)
        b, ok1 = (t1, True) if (beat["id"], pi, "out") in keep else snap_edge(src, t1, "out", thr)
        if not ok0: warn.append(f"{beat['id']}[{pi}] {src} in {t0:.2f}: no silence nearby")
        if not ok1: warn.append(f"{beat['id']}[{pi}] {src} out {t1:.2f}: no silence nearby")
        cur = a
        ws = word_starts(src)
        for r0, r1 in silent_runs(src, a + 0.05, b - 0.05, thr, 0.9):
            if np.any((ws > r0 + 0.12) & (ws < r1 - 0.12)): continue      # a (soft) word inside: not a pause
            if r0 + 0.22 - cur >= 0.4 or np.any((ws > cur - 0.05) & (ws < r0)):    # drop a tiny wordless scrap
                out.append((pi, src, round(cur, 3), round(r0 + 0.22, 3)))
            cur = r1 - 0.22
        if b - cur >= 0.4 or np.any((ws > cur - 0.05) & (ws < b)):
            out.append((pi, src, round(cur, 3), round(b, 3)))
    return out, warn
