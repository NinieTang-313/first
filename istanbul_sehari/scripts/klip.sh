#!/bin/bash
cd "$(dirname "$0")/.."; export SRC=$1
python3 -c "
import sys;sys.path.insert(0,'scripts')
from edl import *
for s,(a,d) in zip(SHOTS,T): print(s[0],s[1],s[2],round(d+.1,3),s[3],'1080:1920' if s[0]=='malam' else '864:1180')" | xargs -P 3 -L 1 bash -c 'ffmpeg -v error -nostdin -y -threads 2 -ss $2 -i "$SRC/$1.mp4" -t $3 -an -vf "setpts=(PTS-STARTPTS)/$4,fps=30,scale=$5:force_original_aspect_ratio=increase:flags=lanczos,crop=$5,eq=saturation=0.84:contrast=0.95:gamma=1.03,colorbalance=rs=0.02:bs=0.01:rm=0.03:bm=-0.02:rh=0.02:bh=-0.05,curves=all='"'"'0/0.06 0.25/0.265 0.5/0.52 0.75/0.765 1/0.96'"'"',noise=alls=4:allf=t,format=yuv420p" -c:v libx264 -crf 16 -preset fast -g 15 -movflags +faststart assets/clips/$0.mp4'
