"""Cut each shot from the raw clips to 1080x1920 @30fps (graded, un-mirrored), then concat to broll.mp4."""
import json, subprocess, sys, os
S = sys.argv[1]
SHOTS = sys.argv[2] if len(sys.argv) > 2 else f"{S}/edit/shots.json"
OUT = sys.argv[3] if len(sys.argv) > 3 else f"{S}/edit/broll.mp4"
shots = json.load(open(SHOTS))
os.makedirs(f"{OUT}.seg", exist_ok=True)
FPS = 30
lst = []
for i, sh in enumerate(shots):
    n = round(sh["t1"] * FPS) - round(sh["t0"] * FPS)
    trc = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=color_transfer",
                          "-of", "csv=p=0", f"{S}/raw/{sh['clip']}.mp4"], capture_output=True, text=True).stdout.strip()
    if trc == "arib-std-b67":   # HLG HDR phone clips -> SDR BT.709
        # standard HDR->SDR (BT.2408 style): reference white 203 nits -> SDR white, soft highlight roll-off, no desaturation
        cs = ["zscale=t=linear:npl=203", "format=gbrpf32le", "zscale=p=bt709", "tonemap=mobius:param=0.5:desat=0",
              "zscale=t=bt709:m=bt709:r=tv", "format=yuv420p"]
    else:                        # SDR BT.601 -> BT.709
        cs = ["colorspace=all=bt709:iall=bt601-6-525:fast=1"]  # matrix tag only, no grade
    vf = cs + ["scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos", "crop=1080:1920", "fps=30"]
    if sh["flip"]: vf.append("hflip")
    vf += ["format=yuv420p"]  # no filter: Ninie wants the original colour
    out = f"{OUT}.seg/s{i:02d}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(sh["in"]), "-i", f"{S}/raw/{sh['clip']}.mp4",
                    "-an", "-vf", ",".join(vf), "-frames:v", str(n), "-c:v", "libx264", "-preset", "medium",
                    "-crf", "16", "-r", "30", "-g", "30", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", out], check=True)
    lst.append(f"file '{out}'")
    print(i, sh["clip"], n, "frames", flush=True)
open(f"{OUT}.seg/list.txt", "w").write("\n".join(lst) + "\n")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{OUT}.seg/list.txt",
                "-c", "copy", OUT], check=True)
print("done")
