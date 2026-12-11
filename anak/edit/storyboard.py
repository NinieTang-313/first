"""Storyboard: mid frame of every shot after crop/punch, caption band (red) and detected faces (green).
usage: storyboard.py out.jpg"""
import json, os, sys, concurrent.futures as cf
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(__file__))
from lib import frame, ROOT

S = json.load(open(f"{ROOT}/edit/shots.json"))
W, H = 1080, 1920

def render(sh):
    img = frame(sh["clip"], sh["in"] + (sh["o1"] - sh["o0"]) / 2)
    x, y, w, h = sh["crop"]
    img = cv2.resize(img[y:y + h, x:x + w], (W, H))
    ov = img.copy()
    cv2.rectangle(ov, (90, 1360), (990, 1530), (0, 0, 255), -1)
    img = cv2.addWeighted(ov, 0.35, img, 0.65, 0)
    for f in sh["faces"]:
        cv2.rectangle(img, (f[0], f[1]), (f[0] + f[2], f[1] + f[3]), (0, 255, 0), 6)
    lab = f"{sh['o0']:.1f} {sh['beat']} {sh['angle']} z{sh['zoom']}"
    cv2.putText(img, lab, (20, 90), cv2.FONT_HERSHEY_SIMPLEX, 2.2, (0, 0, 0), 12)
    cv2.putText(img, lab, (20, 90), cv2.FONT_HERSHEY_SIMPLEX, 2.2, (255, 255, 255), 4)
    return cv2.resize(img, (216, 384))

with cf.ThreadPoolExecutor(6) as ex:
    tiles = list(ex.map(render, S["shots"]))
cols = 10
while len(tiles) % cols: tiles.append(np.zeros_like(tiles[0]))
rows = [np.hstack(tiles[i:i + cols]) for i in range(0, len(tiles), cols)]
cv2.imwrite(sys.argv[1], np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 85])
