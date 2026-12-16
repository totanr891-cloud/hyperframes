#!/bin/bash
set -e
cd "$(dirname "$0")/../.."
O=render/out
printf "file '%s'\n" $PWD/$O/p1.mp4 $PWD/$O/p2.mp4 $PWD/$O/p3.mp4 $PWD/$O/p4.mp4 $PWD/$O/p5.mp4 $PWD/$O/p6.mp4 > $O/concat.txt
ffmpeg -y -v error -f concat -safe 0 -i $O/concat.txt -i work/vo_master.wav -map 0:v:0 -map 1:a:0 \
 -t 413.4 -c:v libx264 -profile:v high -pix_fmt yuv420p -crf 18 -maxrate 7M -bufsize 14M -preset slow \
 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -r 30 \
 -c:a aac -b:a 320k -ar 48000 -movflags +faststart deliver/Fact_TR_Great_Pyramid_FINAL.mp4
