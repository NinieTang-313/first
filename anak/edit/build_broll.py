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
    if sh.get("fit"):
        # whole frame in the middle (top at y 560), blurred and dimmed copy of it filling the 9:16 canvas
        fh = round(1080 * h / w / 2) * 2
        vf += [f"crop={w}:{h}:{x}:{y}", f"fps={FPS}"]
        if sh["clip"] == "v10":                                          # handheld Lumos: stabilise (2-pass vidstab)
            trf = f"{SEG}/s{i:02d}.trf"
            vf += ["scale=1920:-2:flags=lanczos"]
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{sh['in']:.3f}", "-i", f"{RAW}/{sh['clip']}.mp4", "-an",
                            "-vf", ",".join(vf + [f"vidstabdetect=shakiness=7:accuracy=15:result={trf}"]),
                            "-frames:v", str(n), "-f", "null", "-"], check=True)
            vf += [f"vidstabtransform=input={trf}:smoothing=18:optzoom=1:interpol=bicubic", "hqdn3d=1.5:1.5:4:4"]
        vf += ["eq=contrast=1.03:saturation=1.06", "split[a][b]"]
        vf = [",".join(vf),
              "[a]scale=-2:1920,crop=1080:1920,boxblur=40:2,eq=brightness=-0.12:saturation=0.8[bg]",
              f"[b]scale=1080:{fh}:flags=lanczos,unsharp=5:5:0.55:5:5:0[fg]", "[bg][fg]overlay=0:560,format=yuv420p"]
    else:
        lowres = w < 900                     # 720p phone clips (v02, v07): clean noise/blocking *before* the upscale
        vf += [f"crop={w}:{h}:{x}:{y}", f"fps={FPS}"]
        if lowres and not DRAFT: vf += ["hqdn3d=2:1.5:4:3"]
        vf += ["scale=1080:1920:flags=lanczos+accurate_rnd+full_chroma_int"]
        if sh["clip"] == "v10": vf += ["hqdn3d=1.5:1.5:4:4"]                    # low-light action cam
        # light, natural grade: a touch of contrast/saturation and sharpening (no colour cast change)
        sharp = "unsharp=5:5:0.8:3:3:0.25" if lowres and not DRAFT else "unsharp=5:5:0.55:5:5:0"
        vf += ["eq=contrast=1.03:saturation=1.06", sharp, "format=yuv420p"]
    if sh["clip"].endswith(".jpg"):
        inp = ["-loop", "1", "-framerate", str(FPS), "-i", f"{RAW}/{sh['clip']}"]
    else:
        inp = ["-ss", f"{sh['in']:.3f}", "-i", f"{RAW}/{sh['clip']}.mp4"]
    enc = ["-c:v", "libx264", "-preset", "veryfast" if DRAFT else "slow", "-crf", "22" if DRAFT else "14"]
    filt = ["-filter_complex", ";".join(vf)] if sh.get("fit") else ["-vf", ",".join(vf)]
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-an", *filt, "-frames:v", str(n), *enc,
                    "-r", str(FPS), "-g", "30", "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709",
                    "-colorspace", "bt709", out], check=True)
    return out

with cf.ThreadPoolExecutor(4) as ex:
    segs = list(ex.map(render, enumerate(S["shots"])))
open(f"{SEG}/list.txt", "w").write("".join(f"file '{s}'\n" for s in segs))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{SEG}/list.txt", "-c", "copy", OUT], check=True)
d = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", OUT], capture_output=True, text=True).stdout
print("broll", OUT, d.strip(), "expected", S["dur"])
