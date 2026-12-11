"""Shared helpers: frame grabbing and face detection."""
import json, os, subprocess
import numpy as np, cv2
from edl import CAM
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = f"{ROOT}/raw"
DET = f"{ROOT}/models/face_detection_yunet_2023mar.onnx"

def probe(clip):
    p = f"{RAW}/{clip}"
    if clip.endswith(".jpg"):
        return dict(w=2160, h=3840)
    o = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                        "stream=width,height:stream_side_data=rotation", "-of", "json", p], capture_output=True, text=True).stdout
    s = json.loads(o)["streams"][0]
    rot = any(abs(sd.get("rotation", 0)) == 90 for sd in s.get("side_data_list", []))
    w, h = (s["height"], s["width"]) if rot else (s["width"], s["height"])
    return dict(w=w, h=h)

def frame(clip, t, scale_w=960):
    if clip.endswith(".jpg"):
        img = cv2.imread(f"{RAW}/{clip}")
    else:
        out = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", f"{RAW}/{clip}.mp4", "-frames:v", "1",
                              "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout
        img = cv2.imdecode(np.frombuffer(out, np.uint8), cv2.IMREAD_COLOR)
    return img

def faces(img):
    h, w = img.shape[:2]
    s = 960 / max(h, w); small = cv2.resize(img, (int(w * s), int(h * s)))
    d = cv2.FaceDetectorYN.create(DET, "", (small.shape[1], small.shape[0]), 0.6)
    _, r = d.detect(small)
    if r is None: return []
    return [dict(x=float(f[0] / s), y=float(f[1] / s), w=float(f[2] / s), h=float(f[3] / s), sc=float(f[14])) for f in r
            if f[2] / s > w * 0.035]   # ignore tiny background faces (posters, dolls)

def cam_for(src, t):
    for (a, b), cam, off in CAM.get(src, []):
        if a <= t <= b: return cam, off
    return None, None

