#!/bin/bash
# retry missing Wikimedia photos slowly to respect rate limits
P=/home/user/hyperframes/fact_tr_pyramid
for round in 1 2 3 4 5 6; do
  for k in P17 P18 P22 P23 P26 P27 P29 P30 P1 P2 P4 P7 P12 P13 P14 P19 P24 P25; do
    ls $P/photos/$k.* >/dev/null 2>&1 && continue
    python3 -I $P/work/scripts/get_direct.py $P/photos $k
    sleep 25
  done
  sleep 120
done
