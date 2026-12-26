"""Build the B-roll (1080x1920 @30fps, graded, zoom-cropped per shot) and the ambient audio bed
from edit/shots.json.  Usage: python3 build.py <scratch>   (raw clips in <scratch>/raw/cNN.mp4)
Outputs <scratch>/edit/broll.mp4, <scratch>/edit/bed.wav, <scratch>/edit/timeline.json, <scratch>/edit/freeze.png"""
import json, subprocess, sys, os
S = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
shots = json.load(open(os.path.join(HERE, "..", "edit", "shots.json")))
E = f"{S}/edit"; os.makedirs(f"{E}/seg", exist_ok=True)
FPS = 30

def hdr(path):
    return subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=color_transfer",
                           "-of", "csv=p=0", path], capture_output=True, text=True).stdout.strip().strip(",") == "arib-std-b67"

# warm "home video" grade, different from the pink/mocha Elenour looks
HLG = ["zscale=t=linear:npl=203", "format=gbrpf32le", "zscale=p=bt709", "tonemap=mobius:param=0.5:desat=0",
       "zscale=t=bt709:m=bt709:r=tv", "format=yuv420p"]
SDR = ["scale=in_range=pc:out_range=tv", "format=yuv420p"]
GRADE = ["colorchannelmixer=rr=1.02:gg=1.0:bb=0.97", "curves=all='0/0.02 0.25/0.245 0.5/0.515 0.75/0.77 1/0.98'",
         "eq=saturation=1.03", "cas=strength=0.35"]

def vf_for(src, z, cx, cy):
    w, h = 1080 / z, 1920 / z
    x = min(max(cx * 1080 - w / 2, 0), 1080 - w); y = min(max(cy * 1920 - h / 2, 0), 1920 - h)
    return (HLG if hdr(src) else SDR) + [f"crop={w:.2f}:{h:.2f}:{x:.2f}:{y:.2f}", "scale=1080:1920:flags=lanczos", "fps=30"] + GRADE + ["format=yuv420p"]

tl, lst, t = [], [], 0
a_inputs, a_filters = [], []
for i, sh in enumerate(shots):
    n = round(sh["out"] * FPS) - round(sh["in"] * FPS)
    dur = n / FPS
    out = f"{E}/seg/s{i:02d}.mp4"
    if "freeze" in sh:
        fz = sh["freeze"]; src = f"{S}/raw/{fz['clip']}.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(fz["t"]), "-i", src, "-frames:v", "1",
                        "-vf", ",".join(vf_for(src, fz.get("z", 1.0), fz.get("cx", .5), fz.get("cy", .5))[:-1] + ["format=rgb24"]), f"{E}/freeze.png"], check=True)
        # background under the polaroid: the same frame, blurred
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", f"{E}/freeze.png", "-frames:v", str(n),
                        "-vf", ("gblur=sigma=28,eq=brightness=-0.04:saturation=0.85," if fz.get("blur", True) else "") + "format=yuv420p", "-r", "30",
                        "-c:v", "libx264", "-crf", "16", "-g", "30", out], check=True)
    else:
        src = f"{S}/raw/{sh['clip']}.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(sh["in"]), "-i", src, "-an",
                        "-vf", ",".join(vf_for(src, sh["z"], sh["cx"], sh["cy"])), "-frames:v", str(n),
                        "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-r", "30", "-g", "30",
                        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", out], check=True)
    # "stills": extra still frames for the closing card, written as <scratch>/edit/<name>.png
    for st in sh.get("stills", []):
        ssrc = f"{S}/raw/{st['clip']}.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(st["t"]), "-i", ssrc, "-frames:v", "1",
                        "-vf", ",".join(vf_for(ssrc, st.get("z", 1.0), st.get("cx", .5), st.get("cy", .5))[:-1] + ["format=rgb24"]), f"{E}/{st['name']}.png"], check=True)
    lst.append(f"file '{out}'")
    # audio: the clip's own sound, 25 ms fades at each cut so nothing clicks
    # "ain": take the sound from another moment of the same clip (e.g. the MC's line over his podium shot)
    a_inputs += ["-ss", str(sh.get("ain", sh["in"])), "-t", f"{dur:.4f}", "-i", f"{S}/raw/{sh['clip']}.mp4"]
    fo = 1.4 if i == len(shots) - 1 else 0.025
    a_filters.append(f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:{dur:.4f},asetpts=PTS-STARTPTS,"
                     f"volume={sh['gain']},afade=t=in:d=0.025,afade=t=out:st={dur - fo:.4f}:d={fo}[a{i}]")
    tl.append({**sh, "t0": round(t, 4), "t1": round(t + dur, 4)})
    print(i, sh["id"], n, "frames", flush=True)
    t += dur

open(f"{E}/seg/list.txt", "w").write("\n".join(lst) + "\n")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{E}/seg/list.txt", "-c", "copy", f"{E}/broll.mp4"], check=True)
fc = ";".join(a_filters) + ";" + "".join(f"[a{i}]" for i in range(len(shots))) + f"concat=n={len(shots)}:v=0:a=1,"
# clarity: cut rumble, gentle compression so the kids' voices sit forward
fc += "highpass=f=90,lowpass=f=14000,acompressor=threshold=-22dB:ratio=3:attack=8:release=120:makeup=2[out]"
subprocess.run(["ffmpeg", "-v", "error", "-y", *a_inputs, "-filter_complex", fc, "-map", "[out]", "-c:a", "pcm_s16le", f"{E}/bed_raw.wav"], check=True)
json.dump(tl, open(f"{E}/timeline.json", "w"), indent=1)
print("total", round(t, 3))
