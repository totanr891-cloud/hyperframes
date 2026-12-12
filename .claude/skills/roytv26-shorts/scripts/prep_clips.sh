#!/usr/bin/env bash
# AI clip: remove the corner sparkle watermark, 1080x1920 @30, teal/orange grade, sharpen.
#   prep_clips.sh ai IN.mp4 OUT.mp4 [delogo=x:y:w:h on the 720x1280 source; default 566:1128:66:66]
# Real (landscape) footage -> vertical: blurred cover bg + sharp 960x540 card at (60,690).
# Put a `.frame.ghost` at left:54 top:684 w:972 h:552 over it in HTML for the glowing border.
#   prep_clips.sh foot IN.mp4 OUT.mp4 START_SEC [crop=W:H:X:Y to cut a channel logo]
set -euo pipefail
mode=$1; in=$2; out=$3
if [ "$mode" = ai ]; then
  IFS=: read -r x y w h <<< "${4:-566:1128:66:66}"
  ffmpeg -v error -y -i "$in" -an -vf "delogo=x=$x:y=$y:w=$w:h=$h,scale=1080:1920:flags=lanczos,fps=30,colorbalance=rs=-0.04:bs=0.05:rh=0.06:bh=-0.05,eq=contrast=1.06:saturation=1.08,unsharp=5:5:0.6" -c:v libx264 -crf 16 -preset veryfast -pix_fmt yuv420p "$out"
else
  ss=$4; crop=${5:-iw:ih}
  ffmpeg -v error -y -ss "$ss" -t 3.2 -i "$in" -an -filter_complex "[0:v]fps=30,crop=$crop,split[a][b];[a]scale=-2:1920,crop=1080:1920,gblur=sigma=40,eq=brightness=-0.14:saturation=1.2[bg];[b]scale=960:540:flags=lanczos,unsharp=5:5:0.8[fg];[bg][fg]overlay=60:690" -c:v libx264 -crf 16 -preset veryfast -pix_fmt yuv420p "$out"
fi
