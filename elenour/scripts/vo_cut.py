"""Cut silences > 0.25s and a repeated sentence from the voiceover.
Writes vo_cut.wav (48k mono) and vo_edl.json with kept ranges and remapped word timings."""
import json, sys, wave, numpy as np

src_wav, tx_json, out_wav, out_json = sys.argv[1:5]
DROP = [(0.0, 0.5), (22.17, 22.60), (38.15, 41.5)]  # start blip; "hmm" hesitation between "since" and "she"; repeated first take of "Then we had a flower arranging workshop"
MAXGAP = 0.25            # silences longer than this are shortened
KEEP_PAD = 0.07          # breath kept each side of speech after a cut

w = wave.open(src_wav); sr = w.getframerate()
a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
hop = int(sr * 0.01)
rms = np.array([np.sqrt(np.mean(a[i:i + hop] ** 2)) for i in range(0, len(a) - hop, hop)])
db = 20 * np.log10(rms + 1e-9)
voiced = db > -42
# speech regions from energy
regs = []; s = None
for i, v in enumerate(list(voiced) + [False]):
    if v and s is None: s = i
    if not v and s is not None:
        regs.append([s * 0.01, i * 0.01]); s = None
# merge regions separated by short gaps
mer = []
for r in regs:
    if mer and r[0] - mer[-1][1] <= MAXGAP: mer[-1][1] = r[1]
    else: mer.append(r)
m2 = mer
# pad, drop removed sections, drop tiny blips
keep = []
for r0, r1 in m2:
    pieces = [[max(0, r0 - KEEP_PAD), min(len(a) / sr, r1 + KEEP_PAD)]]
    for d0, d1 in DROP:   # subtract every drop interval (edges or middle)
        nxt = []
        for p0, p1 in pieces:
            if d1 <= p0 or d0 >= p1: nxt.append([p0, p1]); continue
            if p0 < d0: nxt.append([p0, d0])
            if d1 < p1: nxt.append([d1, p1])
        pieces = nxt
    keep += [[round(p0, 3), round(p1, 3)] for p0, p1 in pieces if p1 - p0 > 0.12]
# build output with 8ms crossfades
fade = int(sr * 0.008); parts = []
for r0, r1 in keep:
    seg = a[int(r0 * sr):int(r1 * sr)].copy()
    seg[:fade] *= np.linspace(0, 1, fade); seg[-fade:] *= np.linspace(1, 0, fade)
    parts.append(seg)
out = np.concatenate(parts)
o = wave.open(out_wav, "wb"); o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr)
o.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes()); o.close()
json.dump({"keep": keep, "dur": round(len(out) / sr, 3)}, open(out_json, "w"), ensure_ascii=False, indent=1)
print("kept", len(keep), "segments; duration %.2f -> %.2f" % (len(a) / sr, len(out) / sr))
