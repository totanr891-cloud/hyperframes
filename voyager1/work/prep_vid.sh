#!/bin/bash
# name src in dur filter
x() { mkdir -p work/assets/v/$1; rm -f work/assets/v/$1/*.jpg
  ffmpeg -v error -y -ss $3 -i inbox/$2.mp4 -t $4 -vf "$5,fps=30" -q:v 2 -start_number 0 work/assets/v/$1/%04d.jpg
  echo "$1 $(ls work/assets/v/$1 | wc -l)"; }
DL="delogo=x=570:y=1130:w=62:h=62"
AI="$DL,scale=1080:1920:flags=lanczos,unsharp=5:5:0.4"
x ai1 174afecc 0 3.0 "$AI"
x ai2 14e9a60c 2.0 3.0 "$AI"
x ai3 f15809f7 0 5.0 "$AI"
x ai4 9ef96112 0 4.0 "$AI"
x ai5 1b026e72 0 4.0 "$AI"
x ai6 5579c899 0 4.0 "$AI"
x ai7 0678b09c 0 4.0 "$AI"
x f1 fd577f41 3.0 3.0 "scale=780:-2:flags=lanczos,unsharp=5:5:0.3"
x launch 8ffd4bc1 18.4 3.0 "crop=948:720:166:0,scale=948:720:flags=lanczos,unsharp=5:5:0.4"
