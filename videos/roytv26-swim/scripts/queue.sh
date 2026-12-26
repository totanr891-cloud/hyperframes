#!/bin/bash
cd "$(dirname "$0")/.."; mkdir -p renders/log
printf '%s\n' H1 H2 H3 EYE ALONE FEET MAP CAPSIZE HULL SINK GAUGE THREE BOAT2 ROLL FLOAT GULL1 GULL2 WAVE LAVA FOOT1 FOOT2 TUB1 TUB2 DOOR BODY BODY2 LAB LAYER SEAL SHOES DAWN SWIM LAST | xargs -P 2 -I{} sh -c '/opt/v3d/bin/python scripts/render.py {} --thr 2 --spp 8 > renders/log/{}.log 2>&1'
