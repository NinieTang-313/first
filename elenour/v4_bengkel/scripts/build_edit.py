"""v4 bengkel: cut shots from the 3 source clips (EDL) into broll.mp4 (1080x1920@30, graded, un-mirrored)
and build the matching voice track from the Demucs vocal stems (music removed).
usage: build_edit.py <scratch> <edl.json> <outdir>"""
import json, subprocess, sys, os
S, EDL, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
edl = json.load(open(EDL)); FPS = 30
os.makedirs(f"{OUT}/seg", exist_ok=True)
STEM = {"v1": f"{S}/v1_st.wav", "v2": f"{S}/sep/htdemucs/v2_st/vocals.wav", "v3": f"{S}/sep/htdemucs/v3_st/vocals.wav"}
WB = "colorchannelmixer=rr=1:gg=1.02:bb=1.045"
HDR = ["zscale=t=linear:npl=203", "format=gbrpf32le", "zscale=p=bt709", "tonemap=mobius:param=0.5:desat=0",
       "zscale=t=bt709:m=bt709:r=tv", "format=yuv420p"]
def run(a): subprocess.run(a, check=True)
vl, al, t = [], [], 0.0
timeline = []
for i, e in enumerate(edl):
    n = round(e["out"] * FPS) - round(e["in"] * FPS); d = n / FPS
    src = f"{S}/src/{e['src']}.mp4"
    if e["src"] == "v1":   # HLG HDR phone clip
        vf = HDR + ["scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos", "crop=1080:1920", "fps=30",
                    WB, "eq=saturation=1.06", "cas=strength=0.4"]
    else:                  # 720x1280 front camera, mirrored -> flip back so the bottle text reads
        vf = ["colorspace=all=bt709:iall=bt601-6-525:fast=1", "scale=1080:1920:flags=lanczos", "fps=30", "hflip",
              WB, "eq=saturation=1.05:contrast=1.02", "unsharp=5:5:0.7:5:5:0"]
    vf.append("format=yuv420p")
    o = f"{OUT}/seg/v{i:02d}.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{e['in']:.3f}", "-i", src, "-an", "-vf", ",".join(vf), "-frames:v", str(n),
         "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-r", "30", "-g", "30",
         "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", o])
    vl.append(f"file '{o}'")
    # audio: speech pieces go to the voice track, 'bed' pieces (faint room murmur, so a cut never drops to dead silence)
    # go to a separate bed track; the other track gets silence of the same length
    base = ["-ss", f"{e['in']:.3f}", "-t", f"{d:.4f}", "-i", STEM[e["src"]]]
    fades = ["afade=t=in:d=0.02", f"afade=t=out:st={d-0.03:.3f}:d=0.03"]
    sp, bd = f"{OUT}/seg/s{i:02d}.wav", f"{OUT}/seg/b{i:02d}.wav"
    sil = ["-f", "lavfi", "-t", f"{d:.4f}", "-i", "anullsrc=r=48000:cl=mono"]
    if e["audio"] == "speech":
        run(["ffmpeg", "-v", "error", "-y", *base, "-af", ",".join(["aresample=48000"] + fades), "-ac", "1", "-ar", "48000", sp])
        run(["ffmpeg", "-v", "error", "-y", *sil, bd])
    else:
        run(["ffmpeg", "-v", "error", "-y", *sil, sp])
        run(["ffmpeg", "-v", "error", "-y", *base, "-af", ",".join(["aresample=48000", "highpass=f=200", "lowpass=f=2200",
             "dynaudnorm=f=500:g=31:m=4", f"volume={e.get('bed_db', -27)}dB"] + fades), "-ac", "1", "-ar", "48000", bd])
    al.append((sp, bd))
    timeline.append({"id": e["id"], "t0": round(t, 3), "t1": round(t + d, 3), "src": e["src"], "in": e["in"], "audio": e["audio"]})
    t += d
    print(e["id"], n, "frames", flush=True)
open(f"{OUT}/seg/v.txt", "w").write("\n".join(vl) + "\n")
open(f"{OUT}/seg/s.txt", "w").write("".join(f"file '{a}'\n" for a, b in al))
open(f"{OUT}/seg/b.txt", "w").write("".join(f"file '{b}'\n" for a, b in al))
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{OUT}/seg/v.txt", "-c", "copy", f"{OUT}/broll.mp4"])
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{OUT}/seg/s.txt", f"{OUT}/voice_raw.wav"])
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{OUT}/seg/b.txt", f"{OUT}/bed.wav"])
# voice clean-up: rumble cut, gentle denoise of stem artefacts, presence, light compression
VCH = ("highpass=f=85,afftdn=nf=-32:tn=1,equalizer=f=3200:t=q:w=1.2:g=2.5,equalizer=f=250:t=q:w=1:g=-2,"
       "acompressor=threshold=-22dB:ratio=3:attack=8:release=120:makeup=3")
run(["ffmpeg", "-v", "error", "-y", "-i", f"{OUT}/voice_raw.wav", "-af", VCH, f"{OUT}/voice_proc.wav"])
# static gain so the speech alone sits at -17 LUFS mono (about -14 once the renderer plays it on both channels) (no dynamic loudnorm: it would pump the quiet bed up)
m = subprocess.run(["ffmpeg", "-hide_banner", "-i", f"{OUT}/voice_proc.wav", "-af", "ebur128", "-f", "null", "-"],
                   capture_output=True, text=True).stderr
I = float(m.split("Summary:")[1].split("I:")[1].split("LUFS")[0])
run(["ffmpeg", "-v", "error", "-y", "-i", f"{OUT}/voice_proc.wav", "-i", f"{OUT}/bed.wav", "-filter_complex",
     f"[0]volume={-17 - I:.2f}dB[v];[v][1]amix=inputs=2:normalize=0,alimiter=limit=0.89:attack=3:release=60",
     "-ar", "48000", "-ac", "1", f"{OUT}/voice.wav"])
print("speech LUFS before gain", I)
json.dump({"duration": round(t, 3), "shots": timeline}, open(f"{OUT}/timeline.json", "w"), indent=1)
print("total", round(t, 3))
