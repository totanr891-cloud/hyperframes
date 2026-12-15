#!/bin/bash
cd /home/user/hyperframes/roy-planets
mkdir -p renders/chunks
B=(0 28 56 84 109.4)
for i in 0 1 2 3; do
  out=renders/chunks/c$i.mp4
  [ -f "$out" ] && { echo "skip c$i"; continue; }
  node /home/user/hyperframes/skills/hyperframes/scripts/plugin-cli.mjs render -f 30 --crf 16 --start ${B[$i]} --end ${B[$((i+1))]} -o renders/chunks/tmp$i.mp4 --quiet > renders/chunks/log$i.txt 2>&1 && mv renders/chunks/tmp$i.mp4 $out && echo "done c$i" || { echo "FAIL c$i"; tail -20 renders/chunks/log$i.txt; exit 1; }
done
echo ALLDONE
