#!/bin/bash
set -e
cd /home/user/hyperframes/semakau
R=film/renders
: > $R/list.txt
python3 - <<'PY'
import json
m=json.load(open('film/build_meta.json'))
with open('film/renders/list.txt','w') as f:
    for p in '12345678':
        a,b=m['bounds'][p]
        f.write(f"file '/home/user/hyperframes/semakau/film/renders/p{p}.mp4'\noutpoint {b-a:.4f}\n")
PY
# lossless-ish intermediate: concat video (copy) + mix audio
ffmpeg -v error -y -f concat -safe 0 -i $R/list.txt -i audio/final_mix.wav -map 0:v -map 1:a -c:v libx264 -preset ultrafast -qp 0 -r 30 -c:a pcm_s16le -shortest $R/master.mov
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $R/master.mov)
VK=$(python3 -c "import math;print(math.floor(470*8192/$DUR)-192)")
echo "duration $DUR  video kbps $VK"
cd $R
ffmpeg -v error -y -i master.mov -c:v libx264 -preset slow -b:v ${VK}k -pass 1 -passlogfile x264pass -pix_fmt yuv420p -r 30 -an -f mp4 /dev/null
ffmpeg -v error -y -i master.mov -c:v libx264 -preset slow -b:v ${VK}k -pass 2 -passlogfile x264pass -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k -ar 48000 -movflags +faststart ../../FactTR_Semakau_FINAL.mp4
ls -la ../../FactTR_Semakau_FINAL.mp4
