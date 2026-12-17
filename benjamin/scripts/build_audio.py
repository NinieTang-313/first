"""Natural-sound track that follows shots.json. Contiguous shots are cut as one piece (no seams);
each run gets 40 ms fades and its own level. Benjamin's hook is cleaned and lifted so his voice is clear."""
import json, subprocess, sys, numpy as np
SRC, SHOTS, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
J = json.load(open(SHOTS)); shots = J["shots"]; SR = 48000
# runs of contiguous shots
runs = []
for s in shots:
    if runs and runs[-1]["clip"] == s["clip"] and abs(runs[-1]["out"] - s["in"]) < 1e-6:
        runs[-1]["out"] = s["out"]; runs[-1]["frames"] += s["frames"]
    else:
        runs.append(dict(clip=s["clip"], **{"in": s["in"]}, out=s["out"], frames=s["frames"]))
# per-source treatment and target loudness (RMS dBFS of the run)
VOICE = "highpass=f=110,afftdn=nf=-30,equalizer=f=2800:t=q:w=1.2:g=4,equalizer=f=250:t=q:w=1:g=-3"
AMB = "highpass=f=80,afftdn=nf=-32"
TREAT = {"clip06": (VOICE, -19.0), "clip01": ("highpass=f=70", -21.0)}
DEFAULT = (AMB, -25.0)            # crowd/PA bed: kept lower so it never fights the moments that matter
def load(clip, a, n, af):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-i", f"{SRC}/{clip}.mp4", "-t", str(n / SR + 0.001), "-vn",
                        "-af", af, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(r, dtype=np.float32).copy()
    return np.pad(x, (0, max(0, n - len(x))))[:n]
parts = []
for i, r in enumerate(runs):
    n = round(r["frames"] / 30 * SR)
    af, tgt = TREAT.get(r["clip"], DEFAULT)
    x = load(r["clip"], r["in"], n, af)
    rms = 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
    x *= 10 ** ((tgt - rms) / 20)
    f = int(0.04 * SR); ramp = np.linspace(0, 1, f)
    x[:f] *= ramp; x[-f:] *= ramp[::-1]
    if i == len(runs) - 1:          # song: let "this isn't goodbye" finish, then fade before the next line starts
        g = round((7.62 - r["in"]) * SR); h = int(0.30 * SR)
        x[g:g + h] *= np.linspace(1, 0, h)[: len(x[g:g + h])]; x[g + h:] = 0
    parts.append(x)
    print(f"{r['clip']} {r['in']:.2f}-{r['out']:.2f}  rms {rms:.1f} -> {tgt}")
y = np.concatenate(parts + [np.zeros(round(J["end_hold"] * SR), np.float32)])
pk = np.abs(y).max()
if pk > 0.89: y *= 0.89 / pk
st = np.repeat(y[:, None], 2, axis=1)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_s16le", OUT],
               input=st.astype(np.float32).tobytes(), check=True)
print("dur", len(y) / SR)
