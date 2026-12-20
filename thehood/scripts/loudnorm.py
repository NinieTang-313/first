"""Two-pass EBU R128 loudness normalisation of a rendered MP4 (video stream copied). Usage: python3 loudnorm.py in.mp4 out.mp4 [-14]"""
import json, re, subprocess, sys
src, dst = sys.argv[1], sys.argv[2]
I = sys.argv[3] if len(sys.argv) > 3 else "-14"
base = f"loudnorm=I={I}:TP=-2:LRA=11"
err = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", src, "-af", base + ":print_format=json", "-f", "null", "-"],
                     capture_output=True, text=True).stderr
d = json.loads(re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", err).group(0))
af = (f"{base}:measured_I={d['input_i']}:measured_TP={d['input_tp']}:measured_LRA={d['input_lra']}"
      f":measured_thresh={d['input_thresh']}:offset={d['target_offset']}:linear=true")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-c:v", "copy", "-af", af, "-ar", "48000", "-c:a", "aac", "-b:a", "192k",
                "-movflags", "+faststart", dst], check=True)
print("normalised", dst)
