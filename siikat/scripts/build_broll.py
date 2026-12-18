"""Cut + grade every shot in edit/shots.json to 1080x1920 30fps and join them into broll.mp4.
Also builds the two collage panel clips (top: SiiKat pouch, bottom: neon) as 984x560 bands.
usage: build_broll.py <scratch dir with src/> <out dir>"""
import json, subprocess, sys, os
sys.path.insert(0, os.path.dirname(__file__)); from grade import colour_chain
S, OUT = sys.argv[1], sys.argv[2]
FPS = 30
shots = json.load(open(os.path.join(os.path.dirname(__file__), "..", "edit", "shots.json")))
os.makedirs(f"{OUT}/seg", exist_ok=True)
def enc(out): return ["-an", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-r", "30", "-g", "30", "-pix_fmt", "yuv420p",
                      "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", out]
FILL = ["scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos", "crop=1080:1920", "setsar=1"]
lst, t = [], 0.0
only = set(os.environ.get("ONLY", "").split(",")) - {""}
for i, sh in enumerate(shots):
    n = round(sh["dur"] * FPS)
    out = f"{OUT}/seg/{sh['id']}.mp4"
    lst.append(f"file '{os.path.abspath(out)}'")
    sh["t0"] = round(t, 4); t += n / FPS; sh["t1"] = round(t, 4)
    if os.path.exists(out) and sh["id"] not in only: continue   # reuse cut shots; ONLY=id,id forces a re-cut
    if "img" in sh:
        src = f"{S}/src/{sh['img']}"
        if sh.get("fit") == "contain":   # whole photo, on a blurred copy of itself
            fc = (f"[0]split[a][b];[a]{','.join(FILL)},gblur=sigma=40,eq=brightness=-0.06[bg];"
                  f"[b]scale=1080:-2:flags=lanczos[fg];[bg][fg]overlay=0:(H-h)/2,fps={FPS},format=yuv420p")
        elif sh.get("fit") == "blur":    # soft glow background for the end card
            fc = f"[0]{','.join(FILL)},gblur=sigma=26,eq=brightness=-0.04:saturation=0.9,fps={FPS},format=yuv420p"
        else:
            fc = f"[0]{','.join(colour_chain(src) + FILL)},fps={FPS}"
        cmd = ["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", str(FPS), "-i", src, "-filter_complex", fc, "-frames:v", str(n)]
    else:
        src = f"{S}/src/{sh['clip']}.mp4"
        vf = colour_chain(src) + FILL
        if sh.get("slow"):   # stretch sh['src'] seconds of footage to sh['dur'] with motion interpolation
            vf += [f"setpts={sh['dur'] / sh['src']:.4f}*PTS", f"minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1"]
        else:
            vf += [f"fps={FPS}"]
        vf += sh.get("fix", [])
        cmd = ["ffmpeg", "-v", "error", "-y", "-ss", str(sh["in"]), "-i", src, "-vf", ",".join(vf), "-frames:v", str(n)]
    subprocess.run(cmd + enc(out), check=True)
    print(f"{i:02d} {sh['id']:8s} {sh['t0']:7.2f}-{sh['t1']:7.2f}", flush=True)
json.dump(shots, open(f"{OUT}/shots_timed.json", "w"), indent=1)
open(f"{OUT}/seg/list.txt", "w").write("\n".join(lst) + "\n")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{OUT}/seg/list.txt", "-c", "copy",
                "-movflags", "+faststart", f"{OUT}/broll.mp4"], check=True)
# collage panels: (clip, in, dur, crop centre y in the 1080x1920 frame)
PANELS = json.load(open(os.path.join(os.path.dirname(__file__), "..", "edit", "panels.json")))
for name, p in PANELS.items():
    if os.path.exists(f"{OUT}/panel_{name}.mp4") and f"panel_{name}" not in only: continue
    src = f"{S}/src/{p['clip']}.mp4"
    h = 615   # 1080x615 band = 984x560 panel aspect
    y = max(0, min(1920 - h, p["cy"] - h // 2))
    vf = colour_chain(src) + FILL + [f"fps={FPS}", f"crop=1080:{h}:0:{y}", "scale=984:560:flags=lanczos"]
    if p.get("speed", 1) != 1: vf.insert(-3, f"setpts={1/p['speed']:.4f}*PTS")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(p["in"]), "-i", src, "-vf", ",".join(vf),
                    "-frames:v", str(round(p["dur"] * FPS))] + enc(f"{OUT}/panel_{name}.mp4"), check=True)
    print("panel", name, flush=True)
print("total", round(t, 2), "s")
