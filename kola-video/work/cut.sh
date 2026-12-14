#!/bin/bash
# cut.sh SRC START DUR OUTNAME [extra vf]
U=/root/.claude/uploads/fab603ca-8c39-5e4b-86ee-47f150bc1e97
src=$(ls $U/$1*.mp4 | head -1)
ffmpeg -v error -y -ss $2 -t $3 -i "$src" -vf "scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,fps=30,eq=contrast=1.05:saturation=0.88:gamma=0.97${5:+,$5},vignette=PI/5" -an -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p -g 15 -movflags +faststart assets/clips/$4.mp4
