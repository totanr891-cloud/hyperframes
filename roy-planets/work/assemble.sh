#!/bin/bash
set -e
cd /home/user/hyperframes/roy-planets
printf "file 'c0.mp4'\nfile 'c1.mp4'\nfile 'c2.mp4'\nfile 'c3.mp4'\n" > renders/chunks/list.txt
[ -f work/audio/mix.wav ] || python3 work/mix.py
ffmpeg -y -hide_banner -loglevel error -f concat -safe 0 -i renders/chunks/list.txt -i work/audio/mix.wav \
  -map 0:v:0 -map 1:a:0 -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -r 30 -movflags +faststart \
  -c:a aac -b:a 192k -t 109.4 Roy_Tv_26_All_Planets_Earth_Moon.mp4
ffprobe -v error -show_entries format=duration,size -of default=nw=1 Roy_Tv_26_All_Planets_Earth_Moon.mp4
