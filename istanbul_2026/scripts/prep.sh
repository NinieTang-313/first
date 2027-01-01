#!/bin/bash
# potong + slow-mo + warna filem. guna: prep.sh <folder klip asal> <nama> <fail> <mula> <laju> <in> <out>
SRC=$1; n=$2; f=$3; ss=$4; sp=$5
# lead 0.25s sebelum beat + ekor 0.3s untuk crossfade
need=$(python3 -c "print(round($7-$6+0.6,3))")
ffmpeg -v error -nostdin -y -threads 2 -ss $ss -i "$SRC/$f.mp4" -t $need -an -vf "setpts=(PTS-STARTPTS)/$sp,fps=30,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,eq=saturation=0.86:contrast=0.97,colorbalance=rs=0.03:bs=-0.03:rm=0.035:bm=-0.03:rh=0.03:bh=-0.05,curves=all='0/0.045 0.25/0.25 0.5/0.52 0.75/0.77 1/0.965',noise=alls=5:allf=t,format=yuv420p" -c:v libx264 -crf 16 -preset fast -g 15 -movflags +faststart assets/clips/$n.mp4
