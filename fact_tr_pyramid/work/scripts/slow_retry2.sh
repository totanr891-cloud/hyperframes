#!/bin/bash
P=/home/user/hyperframes/fact_tr_pyramid
while pgrep -f slow_retry.sh >/dev/null; do sleep 30; done
for round in $(seq 1 40); do
  for k in P17 P18 P23 E1 P30 P26 P12 P7; do
    ls $P/photos/$k.* >/dev/null 2>&1 && continue
    python3 -I $P/work/scripts/get_direct.py $P/photos $k
    sleep 75
  done
done
