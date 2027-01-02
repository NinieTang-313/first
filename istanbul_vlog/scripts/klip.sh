#!/bin/bash
# klip.sh <folder asal> : potong + warna
cd "$(dirname "$0")/.."; export SRC=$1
python3 -c "
import sys;sys.path.insert(0,'scripts')
from edl import *
for s,(a,d) in zip(SHOTS,T): print(s[0],s[1],s[2],d+.1,s[4])" | xargs -P 3 -L 1 bash -c 'ffmpeg -v error -nostdin -y -threads 2 -ss $2 -i "$SRC/$1.mp4" -t $3 -an -vf "setpts=(PTS-STARTPTS)/$4,fps=30,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,eq=saturation=0.9:contrast=0.98,colorbalance=rs=0.02:bs=-0.02:rm=0.025:bm=-0.02:bh=-0.03,curves=all='"'"'0/0.035 0.25/0.25 0.5/0.515 1/0.975'"'"',format=yuv420p" -c:v libx264 -crf 16 -preset fast -g 15 -movflags +faststart assets/clips/$0.mp4'
