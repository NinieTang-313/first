#!/bin/bash
# strip.sh in.mp4 start dur n out.jpg  -> n frames evenly across [start,start+dur], timestamp labels, one row
in=$1; s=$2; d=$3; n=$4; out=$5
font=$(fc-match -f '%{file}' DejaVuSans:bold)
ffmpeg -v error -y -ss $s -t $d -i "$in" -vf "fps=$n/$d,scale=-2:300,drawtext=fontfile=$font:text='%{eif\:t+$s\:d}.%{eif\:mod((t+$s)*10\,10)\:d}':x=4:y=4:fontsize=18:fontcolor=white:box=1:boxcolor=black@0.6,tile=${n}x1:padding=3" -frames:v 1 "$out"
