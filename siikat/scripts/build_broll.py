"""Cut + grade every shot in edit/shots.json to 1080x1920 30fps and join them into broll.mp4.
Also builds the two collage panel clips (top: SiiKat pouch, bottom: neon) as 984x560 bands.
usage: build_broll.py <scratch dir with src/> <out dir>
env: SHOTS=edit_v2/shots.json (default edit/shots.json), LOOK=sage (default cream), ONLY=id,id (force re-cut)
A shot's "audio": {"cont": true} continues the previous shot's soundbite seamlessly (same gain, no fade at the join)."""
import json, subprocess, sys, os
sys.path.insert(0, os.path.dirname(__file__)); from grade import colour_chain
S, OUT = sys.argv[1], sys.argv[2]
FPS = 30
HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SHOTS = os.path.join(HERE, os.environ.get("SHOTS", "edit/shots.json"))
LOOK = os.environ.get("LOOK", "cream")
shots = json.load(open(SHOTS))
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
    sig = json.dumps(dict({k: v for k, v in sh.items() if k not in ("t0", "t1", "audio", "sec")}, look=LOOK), sort_keys=True)
    if os.path.exists(out) and sh["id"] not in only and os.path.exists(out + ".sig") and open(out + ".sig").read() == sig:
        continue   # reuse a cut shot whose parameters are unchanged; ONLY=id,id forces a re-cut
    if "img" in sh:
        src = f"{S}/src/{sh['img']}"
        if sh.get("fit") == "contain":   # whole photo, on a blurred copy of itself
            fc = (f"[0]split[a][b];[a]{','.join(FILL)},gblur=sigma=40,eq=brightness=-0.06[bg];"
                  f"[b]scale=1080:-2:flags=lanczos[fg];[bg][fg]overlay=0:(H-h)/2,fps={FPS},format=yuv420p")
        elif sh.get("fit") == "blur":    # soft glow background for the end card
            fc = f"[0]{','.join(FILL)},gblur=sigma=26,eq=brightness=-0.04:saturation=0.9,fps={FPS},format=yuv420p"
        else:
            fc = f"[0]{','.join(colour_chain(src, LOOK) + FILL)},fps={FPS}"
        cmd = ["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", str(FPS), "-i", src, "-filter_complex", fc, "-frames:v", str(n)]
    else:
        src = f"{S}/src/{sh['clip']}.mp4"
        vf = colour_chain(src, LOOK) + FILL
        if sh.get("slow"):   # stretch sh['src'] seconds of footage to sh['dur'] with motion interpolation
            vf += [f"setpts={sh['dur'] / sh['src']:.4f}*PTS", f"minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1"]
        else:
            vf += [f"fps={FPS}"]
        vf += sh.get("fix", [])
        cmd = ["ffmpeg", "-v", "error", "-y", "-ss", str(sh["in"]), "-i", src, "-vf", ",".join(vf), "-frames:v", str(n)]
    subprocess.run(cmd + enc(out), check=True)
    got = int(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries", "stream=nb_read_packets",
                              "-of", "csv=p=0", out], capture_output=True, text=True).stdout.strip())
    if got != n: sys.exit(f"{sh['id']}: got {got} frames, need {n} (source too short for in+dur?)")
    open(out + ".sig", "w").write(sig)
    print(f"{i:02d} {sh['id']:8s} {sh['t0']:7.2f}-{sh['t1']:7.2f}", flush=True)
json.dump(shots, open(f"{OUT}/shots_timed.json", "w"), indent=1)
open(f"{OUT}/seg/list.txt", "w").write("\n".join(lst) + "\n")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{OUT}/seg/list.txt", "-c", "copy",
                "-movflags", "+faststart", f"{OUT}/broll.mp4"], check=True)
# collage panels: (clip, in, dur, crop centre y in the 1080x1920 frame)
PJ = os.path.join(os.path.dirname(SHOTS), "panels.json")
PANELS = json.load(open(PJ)) if os.path.exists(PJ) else {}
for name, p in PANELS.items():
    if os.path.exists(f"{OUT}/panel_{name}.mp4") and f"panel_{name}" not in only: continue
    src = f"{S}/src/{p['clip']}.mp4"
    h = 615   # 1080x615 band = 984x560 panel aspect
    y = max(0, min(1920 - h, p["cy"] - h // 2))
    vf = colour_chain(src, LOOK) + FILL + [f"fps={FPS}", f"crop=1080:{h}:0:{y}", "scale=984:560:flags=lanczos"]
    if p.get("speed", 1) != 1: vf.insert(-3, f"setpts={1/p['speed']:.4f}*PTS")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(p["in"]), "-i", src, "-vf", ",".join(vf),
                    "-frames:v", str(round(p["dur"] * FPS))] + enc(f"{OUT}/panel_{name}.mp4"), check=True)
    print("panel", name, flush=True)
print("total", round(t, 2), "s")

# ---- speaker soundbites: one 48 kHz track aligned to the b-roll, silence where Ninie's VO goes ----
SR = 48000
os.makedirs(f"{OUT}/aud", exist_ok=True)
alst = []
def loudness(path):
    r = subprocess.run(["ffmpeg", "-v", "info", "-i", path, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    vals = [l.split("I:")[1].split("LUFS")[0] for l in r.splitlines() if l.strip().startswith("I:")]
    return float(vals[-1])
gain = 0.0
for j, sh in enumerate(shots):
    n = round(sh["dur"] * FPS) * (SR // FPS)          # exact samples for the shot's frames
    nxt = shots[j + 1].get("audio", {}) if j + 1 < len(shots) else {}
    out = f"{OUT}/aud/{sh['id']}.wav"
    if "audio" in sh:
        a = sh["audio"]; raw = f"{OUT}/aud/{sh['id']}_raw.wav"
        clean = ["highpass=f=90", "lowpass=f=10000", "afftdn=nf=-30:tn=1", "acompressor=threshold=-24dB:ratio=2.5:attack=8:release=120"]
        pre = min(0.5, a["in"])   # denoiser/compressor settle on half a second of pre-roll, trimmed off again
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a["in"] - pre), "-i", f"{S}/src/{a['clip']}.mp4", "-vn", "-ac", "1", "-ar", str(SR),
                        "-af", ",".join(clean + [f"atrim=start={pre}", "asetpts=PTS-STARTPTS"]), "-t", str(sh["dur"] + 0.5 + pre), raw], check=True)
        if not a.get("cont"): gain = -18.0 - loudness(raw)   # a continued piece keeps the gain of the piece before it
        d = n / SR
        fades = ([] if a.get("cont") else ["afade=t=in:d=0.06"]) + ([] if nxt.get("cont") else [f"afade=t=out:st={d - 0.08:.3f}:d=0.08"])
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af",
                        ",".join([f"volume={gain:.2f}dB", "alimiter=limit=0.89:level=false", f"atrim=end_sample={n}", f"apad=whole_len={n}"] + fades),
                        "-ac", "2", "-c:a", "pcm_s16le", out], check=True)
        print("audio", sh["id"], f"gain {gain:+.1f} dB", flush=True)
    else:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"anullsrc=r={SR}:cl=stereo", "-af", f"atrim=end_sample={n}",
                        "-c:a", "pcm_s16le", out], check=True)
    alst.append(f"file '{os.path.abspath(out)}'")
open(f"{OUT}/aud/list.txt", "w").write("\n".join(alst) + "\n")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{OUT}/aud/list.txt", "-c", "copy", f"{OUT}/speakers.wav"], check=True)
print("speakers.wav", round(sum(round(s["dur"] * FPS) for s in shots) / FPS, 3), "s")
