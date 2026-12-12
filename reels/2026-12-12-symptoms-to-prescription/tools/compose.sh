#!/bin/bash
# 2026-W50: ink base + Higgsfield clip A (src 0–5.0 s, slowed 1.045× → reel 2.705–7.93) and clip B (src from $1 → reel 23.02–25.92), overlay frames and the mix on top.
set -e; cd "$(dirname "$0")/.."
BS=${1:-0.8}
V="scale=1080:1920:flags=lanczos,unsharp=5:5:0.6,setsar=1,fps=30,format=yuv420p"
ffmpeg -v error -y -f lavfi -i color=c=0x070C1F:s=1080x1920:r=30:d=30 \
 -t 5.0 -i assets/clips/clipA.mp4 -ss $BS -t 2.95 -i assets/clips/clipB.mp4 \
 -framerate 30 -i out/frames/f%04d.png -i assets/audio/mix.wav \
 -filter_complex "[1:v]setpts=1.045*(PTS-STARTPTS),$V,setpts=PTS-STARTPTS+2.705/TB[a];[2:v]$V,setpts=PTS-STARTPTS+23.02/TB[b];[0:v][a]overlay=eof_action=pass:enable='between(t,2.705,7.93)'[x];[x][b]overlay=eof_action=pass:enable='between(t,23.02,25.92)'[y];[y][3:v]overlay=format=auto,format=yuv420p[v]" \
 -map "[v]" -map 4:a -c:v libx264 -preset slow -crf 19 -profile:v high -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k -ar 48000 -movflags +faststart -t 30 out/final.mp4
ls -la out/final.mp4
