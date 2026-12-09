"""Map the old edit timeline onto the new voiceover: align old/new words, then piecewise-linear time map."""
import json, sys, re, difflib, numpy as np
S = sys.argv[1]
norm = lambda t: re.sub(r"[^a-z0-9]", "", t.lower())
old = [w for s in json.load(open(f"{S}/vo/vo_cut.json"))["segments"] for w in s["words"]]
new = [w for s in json.load(open(f"{S}/vo2/cut.json"))["segments"] for w in s["words"]]
a = [norm(w["w"]) for w in old]; b = [norm(w["w"]) for w in new]
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
anc = [(0.0, 0.0)]
for blk in sm.get_matching_blocks():
    for k in range(blk.size):
        o, n = old[blk.a + k], new[blk.b + k]
        anc += [(o["s"], n["s"]), (o["e"], n["e"])]
OLD_DUR, NEW_DUR = 58.57, 51.6
anc.append((57.92, 50.97)); anc.append((OLD_DUR, NEW_DUR))
anc = sorted(set(anc))
# keep monotonic
mono = [anc[0]]
for x, y in anc[1:]:
    if x > mono[-1][0] and y > mono[-1][1]: mono.append((x, y))
ox, oy = np.array(mono).T
f = lambda t: float(np.interp(t, ox, oy))
json.dump({"anchors": mono}, open(f"{S}/vo2/timemap.json", "w"))
shots = json.load(open(f"{S}/edit/shots.json"))
out = []
for sh in shots:
    x = dict(sh)
    x["t0"] = round(round(f(sh["t0"]) * 30) / 30, 3); x["t1"] = round(round(f(sh["t1"]) * 30) / 30, 3)
    if "punch" in sh: x["punch"] = round(f(sh["punch"]), 2)
    out.append(x)
out[0]["t0"] = 0.0; out[-1]["t1"] = NEW_DUR
for i, x in enumerate(out):
    print(i, x["clip"], "%.2f-%.2f (%.2fs)  old %.2f-%.2f" % (x["t0"], x["t1"], x["t1"] - x["t0"], shots[i]["t0"], shots[i]["t1"]), x["note"])
open(f"{S}/edit/shots_v2.json", "w").write("[\n" + ",\n".join(" " + json.dumps(x) for x in out) + "\n]\n")
print("matched words:", sum(b.size for b in sm.get_matching_blocks()), "of", len(a), len(b))
for t in (1.9, 13.1, 32.47, 4.30, 16.30, 46.57, 47.31): print("map", t, "->", round(f(t), 2))
