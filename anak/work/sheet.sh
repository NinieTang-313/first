#!/bin/bash
# usage: sheet.sh input.mp4 outdir   -> contact sheet, 24 frames evenly spaced, timestamp on each
in="$1"; out="$2"; n=$(basename "$in" .mp4)
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$in")
step=$(python3 -c "print(max(1.0,$d/24))")
font=$(fc-match -f '%{file}' DejaVuSans:bold)
ffmpeg -v error -y -skip_frame nokey -i "$in" -vf "fps=1/$step,scale=240:-2,drawtext=fontfile=$font:text='%{pts\:hms}':x=6:y=6:fontsize=20:fontcolor=white:box=1:boxcolor=black@0.6,tile=8x3:padding=4" -frames:v 1 -fps_mode vfr "$out/${n}_sheet.jpg"
