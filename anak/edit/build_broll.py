"""Render every shot of edit/shots.json to 1080x1920@30 (crop, colour-managed, light grade) and concat to hf/assets/broll.mp4.
usage: build_broll.py [--draft]"""
import json, os, subprocess, sys, concurrent.futures as cf
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = f"{ROOT}/raw"
S = json.load(open(f"{ROOT}/edit/shots.json"))
DRAFT = "--draft" in sys.argv
OUT = f"{ROOT}/hf/assets/broll.mp4"
SEG = f"{ROOT}/work/seg"
os.makedirs(SEG, exist_ok=True); os.makedirs(os.path.dirname(OUT), exist_ok=True)
FPS = 30

def transfer(clip):
    if clip.endswith(".jpg"): return "jpg"
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=color_transfer,color_space",
                        "-of", "csv=p=0", f"{RAW}/{clip}.mp4"], capture_output=True, text=True).stdout.strip()
    return r

HLG = ["zscale=t=linear:npl=203", "format=gbrpf32le", "zscale=p=bt709", "tonemap=mobius:param=0.5:desat=0",
       "zscale=t=bt709:m=bt709:r=tv", "format=yuv420p"]

def render(i_sh):
    i, sh = i_sh
    n = round(sh["o1"] * FPS) - round(sh["o0"] * FPS)
    out = f"{SEG}/s{i:02d}.mp4"
    tr = transfer(sh["clip"])
    x, y, w, h = sh["crop"]
    vf = []
    if "arib-std-b67" in tr: vf += HLG                                     # phone HDR (HLG) clips
    elif "bt470bg" in tr or "smpte170m" in tr: vf += ["colorspace=all=bt709:iall=bt601-6-625:fast=1"]
    vf += [f"crop={w}:{h}:{x}:{y}", "scale=1080:1920:flags=lanczos", f"fps={FPS}"]
    if sh["clip"] == "v10": vf += ["hqdn3d=1.5:1.5:4:4"]                    # low-light action cam
    # light, natural grade: a touch of contrast/saturation and sharpening (no colour cast change)
    vf += ["eq=contrast=1.03:saturation=1.06", "unsharp=5:5:0.55:5:5:0", "format=yuv420p"]
    if sh["clip"].endswith(".jpg"):
        inp = ["-loop", "1", "-framerate", str(FPS), "-i", f"{RAW}/{sh['clip']}"]
    else:
        inp = ["-ss", f"{sh['in']:.3f}", "-i", f"{RAW}/{sh['clip']}.mp4"]
    enc = ["-c:v", "libx264", "-preset", "veryfast" if DRAFT else "medium", "-crf", "22" if DRAFT else "15"]
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-an", "-vf", ",".join(vf), "-frames:v", str(n), *enc,
                    "-r", str(FPS), "-g", "30", "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709",
                    "-colorspace", "bt709", out], check=True)
    return out

with cf.ThreadPoolExecutor(4) as ex:
    segs = list(ex.map(render, enumerate(S["shots"])))
open(f"{SEG}/list.txt", "w").write("".join(f"file '{s}'\n" for s in segs))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{SEG}/list.txt", "-c", "copy", OUT], check=True)
d = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", OUT], capture_output=True, text=True).stdout
print("broll", OUT, d.strip(), "expected", S["dur"])
