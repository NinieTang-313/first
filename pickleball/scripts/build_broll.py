"""Pickleball short: cut each shot from the raw 4K HLG clips into 1080x1920 @30fps with the 'film' grade,
then concat to broll.mp4. Also builds the matching court-audio track (court.wav) from the same in/out points.

usage: python3 build_broll.py <scratch dir with raw/clipNN.mov> <shots.json> <out dir>
Each shot: clip, in, out (source seconds), z (static crop zoom from the source), fx/fy (crop centre 0-1), gain (audio),
optional kx/ky (keyframed crop centre), speed (slow motion), blur (privacy blur).
A shot with "photo" (a file in raw/) is a still: blurred backdrop here + <id>_card.jpg for a polaroid card in HyperFrames,
with "audio": {clip, in, gain} for ambience.
"""
import json, subprocess, sys, os

S, SHOTS, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(f"{OUT}/seg", exist_ok=True)
FPS = 30
shots = json.load(open(SHOTS))

# HLG -> SDR BT.709 (reference white to SDR white, soft highlight roll-off)
HDR = ["zscale=t=linear:npl=203", "format=gbrpf32le", "zscale=p=bt709", "tonemap=mobius:param=0.5:desat=0",
       "zscale=t=bt709:m=bt709:r=tv", "format=yuv420p"]
# 'film' look: lifted matte blacks, soft highlights, warm highlights / cool shadows, slightly muted, fine grain
FILM = ["colorchannelmixer=rr=1:gg=1.0:bb=1.03",
        "curves=all='0/0.04 0.25/0.25 0.5/0.52 0.75/0.77 1/0.96'",
        "colorbalance=rs=-0.02:gs=0.01:bs=0.03:rh=0.04:gh=0.01:bh=-0.04",
        "eq=saturation=0.9:contrast=1.02", "cas=strength=0.35", "noise=alls=5:allf=t"]

import hashlib
def nframes(sh):   # output frames; slow-motion shots ('speed' < 1) stretch the source (60fps sources -> clean 0.5x)
    sp = sh.get("speed", 1.0)
    return round(sh["out"] * FPS) - round(sh["in"] * FPS) if sp == 1.0 else round((sh["out"] - sh["in"]) / sp * FPS)
def track(keys, default):
    """Piecewise-linear crop centre over the shot ('kx'/'ky': [[source sec, 0-1], ...]) as an ffmpeg expression in t,
    where t is seconds since the shot's in-point (input is seeked, so timestamps restart at 0)."""
    if not keys: return str(default)
    k = [(round(ts - 0, 3), v) for ts, v in keys]
    e = str(k[-1][1])
    for (t0, v0), (t1, v1) in reversed(list(zip(k, k[1:]))):
        e = f"if(lt(t\\,{t1})\\,{v0}+({v1}-{v0})*(t-{t0})/{t1 - t0}\\,{e})"
    return f"if(lt(t\\,{k[0][0]})\\,{k[0][1]}\\,{e})"
vlist, alist, t = [], [], 0.0
for i, sh in enumerate(shots):
    # segments are cached by their cut/crop/gain/speed settings, so a recut only re-encodes shots that changed
    extra = [sh.get(k) for k in ("speed", "kx", "ky", "blur", "photo", "card", "audio", "cards", "fade_out")]
    key = hashlib.md5(json.dumps([sh[k] for k in ("clip", "in", "out")] + [sh.get(k) for k in ("z", "fx", "fy", "gain")]
                                 + ([extra] if any(x is not None for x in extra) else [])).encode()).hexdigest()[:8]
    out, aout = f"{OUT}/seg/v_{sh['id']}_{key}.mp4", f"{OUT}/seg/a_{sh['id']}_{key}.wav"
    n = nframes(sh)
    if os.path.exists(out) and os.path.exists(aout) and (not sh.get("photo") or os.path.exists(f"{OUT}/{sh['id']}_card0.jpg")):
        vlist.append(f"file '{out}'"); alist.append(f"file '{aout}'")
        print(f"{i:2d} {sh['id']:9s} {t:6.2f}-{t + n / FPS:6.2f}  (cached)", flush=True); t += n / FPS
        continue
    sp = sh.get("speed", 1.0)
    if sh.get("photo"):
        # still photo: blurred, dimmed full-frame backdrop with a slow push (the sharp photo itself is laid on top
        # as a polaroid card by HyperFrames); court ambience borrowed from another clip so the sound doesn't drop out
        ph = f"{S}/raw/{sh['photo']}"
        bg = ("crop=w=trunc(ih*9/16/2)*2:h=ih:x=(iw-ow)/2:y=0,scale=1080:1920:flags=lanczos,gblur=sigma=28,"
              "eq=brightness=-0.10:saturation=0.75,zoompan=z='1.04+0.0012*on':d=1:s=1080x1920:fps=30,"
              + ",".join(FILM) + ",format=yuv420p")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "30", "-i", ph, "-vf", bg,
                        "-frames:v", str(n), "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-r", "30", "-g", "30",
                        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", out], check=True)
        pc = sh.get("card", [0.16, 0.29, 0.84, 0.80])    # polaroid crop (x0,y0,x1,y1, 0-1), same for every card
        for k, cf in enumerate(sh.get("cards", [sh["photo"]])):   # a burst of photos -> a stack of polaroids
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{S}/raw/{cf}", "-vf",
                            f"crop=w=iw*{pc[2]-pc[0]}:h=ih*{pc[3]-pc[1]}:x=iw*{pc[0]}:y=ih*{pc[1]},scale=900:-2:flags=lanczos,"
                            + ",".join(FILM[:4]), "-q:v", "2", f"{OUT}/{sh['id']}_card{k}.jpg"], check=True)
        vlist.append(f"file '{out}'")
        dur = n / FPS
        a = sh["audio"]; asrc = f"{S}/raw/{a['clip']}.mov"
        aidx = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index,codec_name",
                               "-of", "csv=p=0", asrc], capture_output=True, text=True).stdout.split()
        aac = next(l.split(",")[0] for l in aidx if l.endswith("aac"))
        af = f"highpass=f=90,volume={a.get('gain', 0.6)},afade=t=in:d=0.15,afade=t=out:st={dur - 0.15:.3f}:d=0.15"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a["in"]), "-i", asrc, "-map", f"0:{aac}",
                        "-af", af, "-t", f"{dur:.4f}", "-ac", "2", "-ar", "48000", "-c:a", "pcm_s16le", aout], check=True)
        alist.append(f"file '{aout}'")
        print(f"{i:2d} {sh['id']:9s} {t:6.2f}-{t + dur:6.2f}  ({dur:.2f}s, photo)", flush=True)
        t += dur
        continue
    src = f"{S}/raw/{sh['clip']}.mov"
    z = sh.get("z", 1.0)
    # keyframe times in shots.json are source seconds; make them shot-relative
    kx = [[a - sh["in"], v] for a, v in sh.get("kx", [])]; ky = [[a - sh["in"], v] for a, v in sh.get("ky", [])]
    fx, fy = track(kx, sh.get("fx", 0.5)), track(ky, sh.get("fy", 0.5))
    crop = (f"crop=w=trunc(iw/{z}/2)*2:h=trunc(ih/{z}/2)*2:"
            f"x=min(max(({fx})*iw-ow/2\\,0)\\,iw-ow):y=min(max(({fy})*ih-oh/2\\,0)\\,ih-oh)")
    slow = [f"setpts=PTS/{sp}"] if sp != 1.0 else []
    post = [crop, "scale=1080:1920:flags=lanczos"] + slow + ["fps=30"] + FILM + ["format=yuv420p"]
    bl = sh.get("blur")
    if bl:
        # privacy blur, in source coordinates (0-1), keyframed centre [[source sec, cx, cy], ...]; feathered ellipse
        k = [[a - sh["in"], cx, cy] for a, cx, cy in bl["k"]]
        cx, cy = track([[a, c] for a, c, _ in k], 0.5), track([[a, c] for a, _, c in k], 0.5)
        bw, bh = f"trunc(iw*{bl['w']}/2)*2", f"trunc(ih*{bl['h']}/2)*2"
        alpha = "255*clip(2.5*(1-(pow((X-W/2)/(W/2),2)+pow((Y-H/2)/(H/2),2))),0,1)"
        graph = (",".join(HDR) + ",split[m][b];"
                 f"[b]crop=w={bw}:h={bh}:x=({cx})*iw-ow/2:y=({cy})*ih-oh/2,gblur=sigma={bl.get('sigma', 45)},"
                 f"format=yuva420p,geq=lum='lum(X,Y)':cb='cb(X,Y)':cr='cr(X,Y)':a='{alpha}'[p];"
                 f"[m][p]overlay=x=({cx})*W-w/2:y=({cy})*H-h/2:eval=frame:format=yuv420," + ",".join(post))
    else:
        graph = ",".join(HDR + post)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(sh["in"]), "-i", src, "-an", "-vf", graph,
                    "-frames:v", str(n), "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-r", "30", "-g", "30",
                    "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", out], check=True)
    vlist.append(f"file '{out}'")
    # audio: stereo AAC track (clip01 has the 4ch APAC first, so pick the aac stream explicitly)
    dur = n / FPS
    aidx = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index,codec_name",
                           "-of", "csv=p=0", src], capture_output=True, text=True).stdout.split()
    aac = next(l.split(",")[0] for l in aidx if l.endswith("aac"))
    g = sh.get("gain", 1.0)
    tempo = f"atempo={sp}," if sp != 1.0 else ""   # slow-mo keeps the court sound's pitch, just stretched
    fo = sh.get("fade_out")   # shot-relative second from which the shot is muted (short fade just before it)
    af = (f"{tempo}highpass=f=90,volume={g},afade=t=in:d=0.02,"
          + (f"afade=t=out:st={fo - 0.15:.3f}:d=0.15" if fo else f"afade=t=out:st={dur - 0.03:.3f}:d=0.03"))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(sh["in"]), "-i", src, "-map", f"0:{aac}",
                    "-af", af, "-t", f"{dur:.4f}", "-ac", "2", "-ar", "48000", "-c:a", "pcm_s16le", aout], check=True)
    alist.append(f"file '{aout}'")
    print(f"{i:2d} {sh['id']:9s} {t:6.2f}-{t + dur:6.2f}  ({dur:.2f}s)", flush=True)
    t += dur

open(f"{OUT}/seg/v.txt", "w").write("\n".join(vlist) + "\n")
open(f"{OUT}/seg/a.txt", "w").write("\n".join(alist) + "\n")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{OUT}/seg/v.txt", "-c", "copy",
                f"{OUT}/broll.mp4"], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{OUT}/seg/a.txt",
                "-af", "loudnorm=I=-16:TP=-2:LRA=9", "-ar", "48000", f"{OUT}/court.wav"], check=True)
print("total", round(t, 2))
