"""Convert the raw phone clips (HLG HDR, rotated) to SDR 1080x1920 30fps H.264 + AAC, natural grade,
and the photos to 1080-wide SDR JPEGs. Usage: python3 prep_media.py <raw_dir> <hyperframes_dir>"""
import subprocess, sys, os, glob
RAW, HF = sys.argv[1], sys.argv[2]
WB = "colorchannelmixer=rr=1:gg=1.02:bb=1.04"
HDR = ["zscale=t=linear:npl=203", "format=gbrpf32le", "zscale=p=bt709", "tonemap=mobius:param=0.5:desat=0",
       "zscale=t=bt709:m=bt709:r=tv", "format=yuv420p", WB, "eq=saturation=1.08", "cas=strength=0.4"]
NAMES = {  # raw file -> short asset name
 "VID_20261219_194117": "sign", "VID_20261219_194144": "arrive", "VID_20261219_194338": "mirror",
 "VID_20261219_194418": "walkin", "VID_20261219_194553": "court", "VID_20261219_194712": "adik",
 "VID_20261219_201815": "play", "HnVideoEditor_2026_12_20_003511831": "dance"}
for raw, name in NAMES.items():
    src = f"{RAW}/{raw}.mp4"
    vf = HDR + ["scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos", "crop=1080:1920", "fps=30", "format=yuv420p"]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", ",".join(vf), "-c:v", "libx264", "-preset", "medium",
                    "-crf", "17", "-g", "15", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", f"{HF}/assets/video/{name}.mp4"], check=True)
    print("video", name, flush=True)
PH = {"IMG-20261219-WA0043": "group", "IMG_20261219_195015": "banner"} | {f"IMG_20261219_2018{19+i}": f"serve{i+1}" for i in range(7)}
for raw, name in PH.items():
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{RAW}/{raw}.jpg", "-vf", "scale=1440:-2:flags=lanczos," + WB,
                    "-q:v", "3", f"{HF}/assets/img/{name}.jpg"], check=True)
    print("img", name, flush=True)
