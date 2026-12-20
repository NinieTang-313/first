"""Smooth 0.5x slow-motion clips from the high-frame-rate originals (no audio; ambience comes from the normal-speed file).
arrive: VID_20261219_194144 (60 fps) 7.6-9.2 s -> 3.2 s  (starts after the spoken "Careful eh" at 6.2-6.8 s)
adik:   VID_20261219_194712 (120 fps) 0.1-1.7 s -> 3.2 s
Usage: python3 prep_slowmo.py <raw_dir> <hyperframes_dir>"""
import subprocess, sys
RAW, HF = sys.argv[1], sys.argv[2]
HDR = ["zscale=t=linear:npl=203", "format=gbrpf32le", "zscale=p=bt709", "tonemap=mobius:param=0.5:desat=0",
       "zscale=t=bt709:m=bt709:r=tv", "format=yuv420p", "colorchannelmixer=rr=1:gg=1.02:bb=1.04", "eq=saturation=1.08", "cas=strength=0.4"]
for raw, name, t0, t1 in [("VID_20261219_194144", "arrive_slow", 7.6, 9.2), ("VID_20261219_194712", "adik_slow", 0.1, 1.7)]:
    vf = HDR + ["scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos", "crop=1080:1920",
                "setpts=2.0*(PTS-STARTPTS)", "fps=30", "format=yuv420p"]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t0), "-t", str(t1 - t0), "-i", f"{RAW}/{raw}.mp4", "-an", "-vf", ",".join(vf),
                    "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-g", "15", "-color_primaries", "bt709", "-color_trc", "bt709",
                    "-colorspace", "bt709", "-movflags", "+faststart", f"{HF}/assets/video/{name}.mp4"], check=True)
    print(name, flush=True)
