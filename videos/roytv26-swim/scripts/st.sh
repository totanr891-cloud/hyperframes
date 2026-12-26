#!/bin/bash
# st.sh "u,u" SHOT SHOT ... -> parallel stills, contact sheet
cd "$(dirname "$0")/.."; U=$1; shift; rm -f stills/*.png
n=$#; thr=$(( n>=4 ? 1 : 4/n ))
for s in "$@"; do (timeout ${TO:-100} /opt/v3d/bin/python scripts/render.py $s --stills $U --pct ${P:-42} --spp ${SPP:-10} --thr $thr 2>&1 | egrep "^$s |DONE|Error|error|File \"/home" | tail -6) & done; wait
ls stills/*.png >/dev/null 2>&1 && ffmpeg -v error -y -pattern_type glob -i 'stills/*.png' -vf "scale=${W:-460}:-2,tile=${C:-4}x${R:-1}" -frames:v 1 stills/sheet.jpg
