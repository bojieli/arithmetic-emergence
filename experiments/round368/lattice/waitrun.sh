#!/bin/bash
for name in "$@";do
 while ! test -f "$name.json";do
  if ! pgrep -f '^python3 (long|dress|foldjobs|kicks|follow2).py' >/dev/null; then sleep 7;fi
  sleep 5
 done
done
date -u
python3 analyze.py >metrics.log
python3 summ.py late "$(IFS=,;echo "$*")" J J2 J_slope export_end ex0_end ex1_end ex2_end s detune
python3 fold.py >fold.log; tail -5 fold.log
