"""Cut the source clips into one 1080x1920 30fps B-roll track (no audio).
usage: python3 build_broll.py <src_dir> <shots.json> <out.mp4>
Each shot is cropped by zoom z around anchor (ax, ay) - 0..1 of the free space - which
also hides the captions burned into the source and its bottom disclaimer line
(the composition draws its own disclaimer)."""
import json, subprocess, sys, os, tempfile
src, shots_p, out = sys.argv[1:4]
shots = json.load(open(shots_p))
GRADE = "eq=contrast=1.07:saturation=1.12:gamma=0.98,unsharp=5:5:0.4"
tmp = tempfile.mkdtemp()
parts = []
for s in shots:
    z = s["z"]
    w, h = f"iw/{z}", f"ih/{z}"
    x, y = f"(iw-iw/{z})*{s['ax']}", f"(ih-ih/{z})*{s['ay']}"
    sp = s.get("speed", 1.0)
    slow = f"setpts=PTS/{sp},minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc," if sp != 1.0 else ""
    vf = f"crop={w}:{h}:{x}:{y},scale=1080:1920:flags=lanczos,{slow}fps=30,{GRADE},setsar=1"
    p = os.path.join(tmp, f"s{s['n']:02d}.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(s["in"]), "-i", os.path.join(src, s["clip"] + ".mp4"),
                    "-t", str(s["dur"]), "-an", "-vf", vf, "-c:v", "libx264", "-crf", "14", "-preset", "medium",
                    "-pix_fmt", "yuv420p", p], check=True)
    parts.append(p)
lst = os.path.join(tmp, "list.txt")
open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", out], check=True)
t = 0
for s in shots:
    print(f"{s['n']:2d}  {t:5.2f}-{t+s['dur']:5.2f}  {s['note']}"); t += s["dur"]
print("total", t)
