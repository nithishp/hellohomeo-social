#!/bin/bash
# 2026-W52: ink base + Higgsfield clip A (src 0.2–4.81 → reel 2.315–6.925) and clip B (src 0.6–2.91 → reel 21.355–23.665), overlay frames and the mix.
set -e; cd "$(dirname "$0")/.."
V="scale=1080:1920:flags=lanczos,unsharp=5:5:0.8,eq=saturation=0.95,setsar=1,fps=30,format=yuv420p"
ffmpeg -v error -y -f lavfi -i color=c=0x070C1F:s=1080x1920:r=30:d=30 \
 -ss 0.2 -t 4.61 -i assets/clips/clipA.mp4 -ss 0.6 -t 2.31 -i assets/clips/clipB.mp4 \
 -framerate 30 -i out/frames/f%04d.png -i assets/audio/mix.wav \
 -filter_complex "[1:v]$V,setpts=PTS-STARTPTS+2.315/TB[a];[2:v]$V,setpts=PTS-STARTPTS+21.355/TB[b];[0:v][a]overlay=eof_action=pass:enable='between(t,2.315,6.925)'[x];[x][b]overlay=eof_action=pass:enable='between(t,21.355,23.665)'[y];[y][3:v]overlay=format=auto,format=yuv420p[v]" \
 -map "[v]" -map 4:a -c:v libx264 -preset slow -crf 19 -profile:v high -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k -ar 48000 -movflags +faststart -t 30 out/final.mp4
ls -la out/final.mp4
