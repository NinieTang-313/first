"""Cut each shot to 1080x1920 @30fps (HLG -> SDR, light grade), freeze the last frame for the end card, concat."""
import json, subprocess, sys, os
SRC, SHOTS, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
J = json.load(open(SHOTS)); shots = J["shots"]
os.makedirs(f"{OUT}.seg", exist_ok=True)
WB = "colorchannelmixer=rr=1:gg=1.02:bb=1.04"
HLG = ["zscale=t=linear:npl=203", "format=gbrpf32le", "zscale=p=bt709", "tonemap=mobius:param=0.5:desat=0",
       "zscale=t=bt709:m=bt709:r=tv", "format=yuv420p", WB,
       "curves=all='0/0 0.25/0.235 0.5/0.515 0.75/0.775 1/1'", "eq=saturation=1.14", "vibrance=intensity=0.12", "cas=strength=0.45"]
SDR = ["scale=in_range=full:out_range=tv", "format=yuv420p",   # clip06 is full-range bt709 (yuvj420p)
       "eq=saturation=1.05", "unsharp=5:5:0.6:5:5:0"]
lst = []
for i, sh in enumerate(shots):
    src = f"{SRC}/{sh['clip']}.mp4"
    trc = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=color_transfer",
                          "-of", "csv=p=0", src], capture_output=True, text=True).stdout.strip().strip(",")
    vf = (HLG if trc == "arib-std-b67" else SDR) + ["scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos", "crop=1080:1920", "fps=30"]
    n = sh["frames"]
    if i == len(shots) - 1:
        hold = round(J["end_hold"] * 30); vf.append(f"tpad=stop_mode=clone:stop={hold}"); n += hold
    vf.append("format=yuv420p")
    out = f"{OUT}.seg/s{i:02d}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(sh["in"]), "-i", src, "-an", "-vf", ",".join(vf),
                    "-frames:v", str(n), "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-r", "30", "-g", "30",
                    "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", out], check=True)
    lst.append(f"file '{os.path.abspath(out)}'"); print(i, sh["clip"], n, flush=True)
open(f"{OUT}.seg/list.txt", "w").write("\n".join(lst) + "\n")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{OUT}.seg/list.txt", "-c", "copy", OUT], check=True)
print("done")
