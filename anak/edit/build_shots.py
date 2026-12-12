"""Turn the EDL into shots: split pieces into 2.5-4s shots, pick angle (phone / action-cam) by face visibility,
compute a 9:16 crop that keeps faces in frame and above the caption band. Writes edit/shots.json."""
import json, os, subprocess, sys, concurrent.futures as cf
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(__file__))
from edl import BEATS, CAM, CAM_EXCLUDE, KEEP
from pieces import expand
from lib import frame, faces, cam_for

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = f"{ROOT}/raw"
W, H = 1080, 1920
CAP_TOP, CAP_BOT = 1360, 1530          # caption band (output px); faces must stay above it
TARGET, MAXS = 3.2, 4.0
FIT_Y = 560                            # top of the picture in "fit" shots

# ---- 1. timeline of pieces ----------------------------------------------------------
pieces, T = [], 0.0
for b in BEATS:
    sub, warn = expand(b, KEEP)
    for w in warn: print("cut warning:", w)
    for i, (pi, src, t0, t1) in enumerate(sub):
        d = t1 - t0 + (b.get("tail", 0) if i == len(sub) - 1 else 0)
        pieces.append(dict(beat=b["id"], pi=pi, src=src, t0=t0, t1=t0 + d, o0=T, o1=T + d, vid=b["vid"], first=i == 0,
                           tail=round(d - (t1 - t0), 3)))
        T += d
DUR = round(T, 3)

# ---- 2. shots: L-cut visuals, or split sync pieces --------------------------------------
shots = []
for b in BEATS:
    ps = [p for p in pieces if p["beat"] == b["id"]]
    if isinstance(b["vid"], list):          # explicit visuals over the beat's audio
        o, end = ps[0]["o0"], ps[-1]["o1"]
        for clip, d in b["vid"]:
            d = d if d is not None else end - o
            shots.append(dict(beat=b["id"], clip=clip, src=clip, inn=0.0, o0=o, o1=o + d, force="own", zoom=1.0)); o += d
        continue
    for p in ps:
        pi = p["pi"]
        d = p["o1"] - p["o0"]
        n = max(1, int(round(d / TARGET)))
        if d / n > MAXS: n += 1
        force = b["angles"][pi] if "angles" in b else None
        vs = b.get("vshift", 0.0); vs = vs[pi] if isinstance(vs, list) else vs
        fit = b.get("fit", False); fit = fit[pi] if isinstance(fit, list) else fit
        ff = b.get("focus")
        if ff is not None and isinstance(ff[0], (list, type(None))): ff = ff[pi]     # per-piece focus
        for k in range(n):
            a = p["o0"] + d * k / n
            shots.append(dict(beat=b["id"], src=p["src"], inn=p["t0"] + vs + d * k / n, o0=a, o1=a + d / n,
                              force=force, zoom=b.get("zoom", 1.0), focus_fix=ff, fit=fit))

# ---- 3. analyse angles (cached) --------------------------------------------------------
CACHE = f"{ROOT}/work/face_cache.json"
cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}

def excluded(clip, t, d):
    return any(a < t + d and t < b for a, b in CAM_EXCLUDE.get(clip, []))

def probe_faces(clip, t, d):
    key = f"{clip}|{t:.3f}|{d:.3f}"
    if key in cache: return cache[key]
    fs, wh = [], None
    for f in (0.15, 0.5, 0.85):
        img = frame(clip, t + d * f)
        if img is None: continue
        wh = img.shape[1], img.shape[0]
        fs.append([f for f in faces(img) if f["sc"] >= 0.8])
    cache[key] = dict(faces=fs, w=wh[0], h=wh[1]); return cache[key]

def analyse(sh):
    d = sh["o1"] - sh["o0"]
    out = {"own": dict(clip=sh["src"], t=sh["inn"], **probe_faces(sh["src"], sh["inn"], d))}
    cam, off = cam_for(sh["src"], sh["inn"])
    if cam and not excluded(cam, sh["inn"] + off, d):
        out["cam"] = dict(clip=cam, t=sh["inn"] + off, **probe_faces(cam, sh["inn"] + off, d))
    return out

with cf.ThreadPoolExecutor(6) as ex:
    res = list(ex.map(analyse, shots))
json.dump(cache, open(CACHE, "w"))

def score(a):
    hits = [max((f["w"] * f["h"] for f in fs), default=0) / (a["w"] * a["h"]) for fs in a["faces"]]
    return sum(1 for h in hits if h > 0) / max(1, len(hits))

def main_faces(a):
    """faces that are consistent (seen in >=2 of the 3 samples at about the same place),
    then per sample the largest such face and any face at least 40% of its area"""
    samples = [fs for fs in a["faces"]]
    def seen(f):
        cx, cy, r = f["x"] + f["w"] / 2, f["y"] + f["h"] / 2, max(f["w"], f["h"]) * 0.6
        return sum(any(abs(g["x"] + g["w"] / 2 - cx) < r and abs(g["y"] + g["h"] / 2 - cy) < r for g in fs) for fs in samples)
    need = 2 if sum(1 for fs in samples if fs) >= 2 else 1
    keep = []
    for fs in samples:
        fs = [f for f in fs if seen(f) >= need]
        if not fs: continue
        big = max(f["w"] * f["h"] for f in fs)
        keep += [f for f in fs if f["w"] * f["h"] >= 0.4 * big]
    return keep

def sharpness(a, d):
    """Laplacian variance of the main face (mid sample), on a 160 px wide patch: low = blurred / out of focus"""
    mf = main_faces(a)
    if not mf: return 0.0
    f = max(mf, key=lambda f: f["w"] * f["h"])
    key = f"sharp|{a['clip']}|{a['t']:.3f}|{d:.3f}"
    if key not in cache:
        img = frame(a["clip"], a["t"] + d * 0.5)
        x0, y0 = int(max(0, f["x"] - f["w"] * 0.15)), int(max(0, f["y"] - f["h"] * 0.15))
        patch = img[y0:int(f["y"] + f["h"] * 1.15), x0:int(f["x"] + f["w"] * 1.15)]
        if patch.size == 0: cache[key] = 0.0
        else:
            g = cv2.cvtColor(cv2.resize(patch, (160, int(160 * patch.shape[0] / patch.shape[1]))), cv2.COLOR_BGR2GRAY)
            cache[key] = float(cv2.Laplacian(g, cv2.CV_64F).var())
    return cache[key]

def cam_good(a, d):
    """Lumos camera shot is preferred when Alya's face is there, sharp, and not too close for a 9:16 crop"""
    mf = main_faces(a)
    if score(a) < 0.66 or not mf: return False
    fw = max(f["w"] for f in mf) / 1148          # face width relative to the 9:16 crop of the 4K frame
    return 0.10 <= fw <= 0.55 and sharpness(a, d) >= SHARP_MIN

def gsharp(a, d):
    """whole-frame Laplacian variance at 480 px: low = motion blur / out of focus (toy close-ups are fine above ~200)"""
    key = f"gsharp|{a['clip']}|{a['t']:.3f}|{d:.3f}"
    if key not in cache:
        img = frame(a["clip"], a["t"] + d * 0.5)
        img = img[:2040] if a["clip"] == "v10" else img
        g = cv2.cvtColor(cv2.resize(img, (480, int(480 * img.shape[0] / img.shape[1]))), cv2.COLOR_BGR2GRAY)
        cache[key] = float(cv2.Laplacian(g, cv2.CV_64F).var())
    return cache[key]

SHARP_MIN = 18      # face patch (the Lumos picture is softer than the phone's, but clearly fine above this)
GSHARP_MIN = 200
prev_angle = None
for i, (sh, r) in enumerate(zip(shots, res)):
    d = sh["o1"] - sh["o0"]
    if sh["force"] in r: choice = sh["force"]
    elif "cam" in r and cam_good(r["cam"], d): choice = "cam"
    elif ("cam" in r and prev_angle == "own" and main_faces(r["own"]) and not main_faces(r["cam"])
          and gsharp(r["cam"], d) >= GSHARP_MIN): choice = "cam"          # sharp close-up of the toy as a cutaway
    elif "cam" in r and not main_faces(r["own"]) and score(r["cam"]) > score(r["own"]): choice = "cam"
    else: choice = "own"
    a = r[choice]; prev_angle = choice
    sh["angle"], sh["clip"], sh["in"] = choice, a["clip"], round(a["t"], 3)
    if sh["clip"] == "v10": sh["fit"] = True     # Lumos camera: always the whole landscape frame over a blur (Ninie's choice)
    mf = main_faces(a); sw, shh = a["w"], a["h"]
    if mf:
        big = max(mf, key=lambda f: f["w"] * f["h"])
        fx = float(np.median([f["x"] + f["w"] / 2 for f in mf if f["w"] * f["h"] >= 0.4 * big["w"] * big["h"]]))
        fy = float(np.median([f["y"] + f["h"] / 2 for f in mf if f["w"] * f["h"] >= 0.4 * big["w"] * big["h"]]))
    else:
        fx, fy = sw / 2, shh * 0.4
    if sh.get("focus_fix"): fx, fy = sh["focus_fix"]; sh["nofix"] = True   # hand-set framing: no auto lift/zoom, faces still recorded
    sh["focus"] = [round(fx), round(fy)]
    # base 9:16 window
    if sw > shh:
        ch = 2040; cw = ch * 9 / 16
        base = [float(np.clip(fx - cw / 2, 0, sw - cw)), 0.0, cw, float(ch)]
    else:
        base = [0.0, 0.0, float(sw), float(shh)]
    sh["base"], sh["mf"], sh["src_w"], sh["src_h"] = base, mf, sw, shh

# punch-in on alternate shots of a same-angle run (hides jump cuts)
run = 0
for i, sh in enumerate(shots):
    same = i > 0 and shots[i - 1]["angle"] == sh["angle"] and shots[i - 1]["beat"] == sh["beat"] and not sh["clip"].endswith(".jpg")
    run = run + 1 if same else 0
    sh["punch"] = bool(run % 2 == 1)

def window(base, z, fx, fy):
    x, y, w, h = base
    nw, nh = w / z, h / z
    return [float(np.clip(fx - nw / 2, x, x + w - nw)), float(np.clip(fy - nh * 0.38, y, y + h - nh)), nw, nh]

def out_faces(mf, c):
    s = W / c[2]
    return [[round((f["x"] - c[0]) * s), round((f["y"] - c[1]) * s), round(f["w"] * s), round(f["h"] * s)]
            for f in mf if c[0] <= f["x"] + f["w"] / 2 <= c[0] + c[2] and c[1] <= f["y"] + f["h"] / 2 <= c[1] + c[3]]

for sh in shots:
    z = sh["zoom"] * (1.16 if sh["punch"] and not sh.get("fit") else 1.0)
    c = window(sh["base"], z, *sh["focus"])
    of = out_faces(sh["mf"], c)
    # keep every face above the caption band: zoom a little and lift the face if needed
    def bad(of): return any(f[1] + f[3] > CAP_TOP - 30 and f[1] < CAP_BOT for f in of)
    if bad(of) and sh["mf"] and not sh.get("nofix"):
        top = min(f["y"] for f in sh["mf"])
        for z2 in (z, 1.12, 1.2, 1.28):
            if z2 < z: continue
            bx, by, bw, bh = sh["base"]; nw, nh = bw / z2, bh / z2
            c2 = window(sh["base"], z2, *sh["focus"])
            # lift the picture: crop as low as possible while the highest face keeps 60px of headroom
            c2[1] = float(max(c2[1], min(by + bh - nh, top - 60 * nh / H)))
            of2 = out_faces(sh["mf"], c2)
            z, c, of = z2, c2, of2
            if not bad(of2): break
    if sh.get("fit"):          # whole landscape frame over a blurred copy of itself (face too big for a 9:16 crop)
        sw, shh = sh["src_w"], sh["src_h"]
        bh = 2040 if sh["clip"] == "v10" else shh          # action cam: keep the date stamp out
        c = [0, 0, sw, bh]
        if sh["mf"] and max(f["w"] for f in sh["mf"]) < 0.16 * sw:     # wide shot: a gentle 1.3x, still landscape 16:9
            cw = sw / 1.3; chh = cw * 9 / 16; fx, fy = sh["focus"]
            c = [float(np.clip(fx - cw / 2, 0, sw - cw)), float(np.clip(fy - chh * 0.42, 0, bh - chh)), cw, chh]
        sc = W / c[2]; y0 = FIT_Y
        of = [[round((f["x"] - c[0]) * sc), round((f["y"] - c[1]) * sc + y0), round(f["w"] * sc), round(f["h"] * sc)] for f in sh["mf"]
              if c[0] <= f["x"] + f["w"] / 2 <= c[0] + c[2]]
        z = 1.0
    sh["zoom"] = round(z, 3)
    sh["crop"] = [round(v) for v in c]
    sh["faces"] = of
    sh["o0"], sh["o1"] = round(sh["o0"], 3), round(sh["o1"], 3)
    sh["face_in_band"] = any(f[1] + f[3] > CAP_TOP and f[1] < CAP_BOT for f in of)
    for k in ("base", "mf", "force", "focus_fix", "nofix"): sh.pop(k, None)

json.dump(cache, open(CACHE, "w"))
json.dump(dict(dur=DUR, pieces=pieces, shots=shots), open(f"{ROOT}/edit/shots.json", "w"), indent=1)
for s in shots:
    print(f"{s['o0']:6.2f}-{s['o1']:6.2f} {s['beat']:8s} {s['angle']:3s} {s['clip']:7s} @{s['in']:8.2f} "
          f"crop={s['crop']} z={s['zoom']} faces={len(s['faces'])} band={int(s['face_in_band'])}")
print("duration", DUR, "shots", len(shots))
