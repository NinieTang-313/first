"""Assemble the voice track from the EDL pieces (own-clip/phone audio), level-match pieces, clean and loudness-normalise.
Writes hf/assets/voice.wav (48k mono, -14 LUFS)."""
import json, os, subprocess, sys, wave
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from edl import BEATS
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = json.load(open(f"{ROOT}/edit/shots.json"))
SR = 48000
A48 = f"{ROOT}/work/a48"; os.makedirs(A48, exist_ok=True)
amb = {b["id"]: b.get("ambient") for b in BEATS}

def src(name):
    p = f"{A48}/{name}.wav"
    if not os.path.exists(p):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{ROOT}/raw/{name}.mp4", "-vn", "-ac", "1", "-ar", str(SR), p], check=True)
    w = wave.open(p); return np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768

def p90(x):
    hop = SR // 20
    r = np.array([np.sqrt(np.mean(x[i:i + hop] ** 2)) for i in range(0, len(x) - hop, hop)]) + 1e-9
    return 20 * np.log10(np.percentile(r, 90))

parts, cache = [], {}
pcs = S["pieces"]
T = 0
for k, p in enumerate(pcs):
    if p["src"] not in cache: cache[p["src"]] = src(p["src"])
    a = cache[p["src"]]
    # exact sample count from the video timeline so audio and picture never drift
    n = round(p["o1"] * SR) - round(p["o0"] * SR)
    x = a[round(p["t0"] * SR): round(p["t0"] * SR) + n].copy()
    if len(x) < n: x = np.pad(x, (0, n - len(x)))
    target = -30.0 if amb[p["beat"]] else -15.0
    g = np.clip(target - p90(x), -12, 14)
    x *= 10 ** (g / 20)
    if p.get("tail"):                  # the tail holds the picture only: silence (never the next word)
        keep = n - round(p["tail"] * SR); x[keep:] = 0; f3 = int(SR * 0.03); x[keep - f3:keep] *= np.linspace(1, 0, f3)
    f = int(SR * 0.02)
    x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f)
    if k == len(pcs) - 1:              # gentle fade on the very end
        f2 = int(SR * 0.45); x[-f2:] *= np.linspace(1, 0, f2)
    parts.append(x)
    print(f"{p['beat']:8s} {p['src']} {p['t0']:7.2f} gain {g:+5.1f} dB")
y = np.concatenate(parts)
raw = f"{ROOT}/work/voice_raw.wav"
o = wave.open(raw, "wb"); o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR)
o.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes()); o.close()

# clean-up chain: rumble cut, light denoise, gentle compression, presence, then two-pass loudnorm to -14 LUFS
chain = "highpass=f=80,afftdn=nr=8:nf=-42:tn=1,acompressor=threshold=-22dB:ratio=2.5:attack=6:release=90:makeup=1.5,equalizer=f=3200:t=q:w=1.2:g=2"
m = subprocess.run(["ffmpeg", "-hide_banner", "-i", raw, "-af", chain + ",loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                   capture_output=True, text=True).stderr
js = json.loads(m[m.rindex("{"):m.rindex("}") + 1])
ln = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}"
      f":measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true")
out = f"{ROOT}/hf/assets/voice.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", chain + "," + ln, "-ar", str(SR), "-ac", "1", out], check=True)
print("voice", out, round(len(y) / SR, 3), "s; expected", S["dur"])
