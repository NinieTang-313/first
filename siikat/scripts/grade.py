"""Colour pipeline: HLG (bt2020) -> SDR bt709 tonemap, then a soft beige 'cream' grade (variant B)."""
import subprocess
def hdr_cs(npl=203):
    return [f"zscale=t=linear:npl={npl}", "format=gbrpf32le", "zscale=p=bt709", "tonemap=mobius:param=0.5:desat=0",
            "zscale=t=bt709:m=bt709:r=tv", "format=yuv420p"]
CREAM_HDR = ["colorchannelmixer=rr=0.95:gg=1.01:bb=1.065", "eq=saturation=0.9", "curves=all='0/0.03 0.5/0.52 1/0.98'", "cas=strength=0.3"]
CREAM_SDR = ["eq=saturation=0.95", "curves=all='0/0.03 0.5/0.515 1/0.985'", "unsharp=5:5:0.4:5:5:0"]
def colour_chain(path):
    info = subprocess.run(["ffprobe","-v","error","-select_streams","v:0","-show_entries","stream=color_transfer,pix_fmt",
                           "-of","csv=p=0",path], capture_output=True, text=True).stdout.strip()
    if "arib-std-b67" in info:
        return hdr_cs() + CREAM_HDR
    if "yuvj" in info:            # full-range selfie
        return ["scale=in_range=full:out_range=tv", "format=yuv420p"] + CREAM_SDR
    if path.lower().endswith((".jpg", ".png")):   # retouched photos: already graded
        return ["format=yuv420p"]
    return ["colorspace=all=bt709:iall=bt601-6-525:fast=1"] + CREAM_SDR
