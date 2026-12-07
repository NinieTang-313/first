"""Cut each shot from the raw clips to 1080x1920 @30fps (graded, un-mirrored), then concat to broll.mp4."""
import json, subprocess, sys, os
S = sys.argv[1]
shots = json.load(open(f"{S}/edit/shots.json"))
os.makedirs(f"{S}/edit/seg", exist_ok=True)
FPS = 30
lst = []
for i, sh in enumerate(shots):
    n = round(sh["t1"] * FPS) - round(sh["t0"] * FPS)
    vf = ["scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos", "crop=1080:1920", "fps=30"]
    if sh["flip"]: vf.append("hflip")
    # gentle grade: footage is flat/grey -> a little contrast, warmth and saturation
    vf += ["eq=contrast=1.07:brightness=0.012:saturation=1.10", "colorbalance=rs=0.02:bs=-0.02:rm=0.015:bm=-0.01", "format=yuv420p"]
    out = f"{S}/edit/seg/s{i:02d}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(sh["in"]), "-i", f"{S}/raw/{sh['clip']}.mp4",
                    "-an", "-vf", ",".join(vf), "-frames:v", str(n), "-c:v", "libx264", "-preset", "medium",
                    "-crf", "16", "-r", "30", out], check=True)
    lst.append(f"file '{out}'")
    print(i, sh["clip"], n, "frames", flush=True)
open(f"{S}/edit/seg/list.txt", "w").write("\n".join(lst) + "\n")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{S}/edit/seg/list.txt",
                "-c", "copy", f"{S}/edit/broll.mp4"], check=True)
print("done")
