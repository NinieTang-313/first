"""Finish the HD render: two-pass loudnorm of the rendered mix to -14 LUFS / -1 dBTP (TikTok/Reels/Shorts),
AAC 320k, video stream copied untouched, faststart for quick playback.
usage: finalize.py IN.mp4 OUT.mp4"""
import json, re, subprocess, sys
src, dst = sys.argv[1], sys.argv[2]
LN = "loudnorm=I=-14:TP=-1.0:LRA=11"
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", src, "-vn", "-af", f"{LN}:print_format=json", "-f", "null", "-"],
                   capture_output=True, text=True).stderr
m = json.loads(re.findall(r"\{[^{}]*\}", r)[-1])
print("measured", m["input_i"], "LUFS", m["input_tp"], "dBTP")
af = (f"{LN}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
      f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,aresample=48000")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-map", "0:v:0", "-map", "0:a:0", "-c:v", "copy",
                "-af", af, "-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-movflags", "+faststart", dst], check=True)
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", dst, "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"],
                   capture_output=True, text=True).stderr
print("final", re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1], "LUFS, true peak", re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r)[-1], "dBFS")
