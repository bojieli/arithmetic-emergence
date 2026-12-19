#!/bin/sh
set -eu
export OPENBLAS_NUM_THREADS=1
python3 control.py >control.txt
for p in 200_.25 200_.125 400_.125 400_.0625; do
    python3 power.py "${p%_*}" "${p#*_}" >"d$p"
done
for p in 800_.125 800_.0625 1600_.125; do
    python3 weak.py "${p%_*}" "${p#*_}" >"w$p"
done
for p in 800_.125 1600_.125; do
    python3 strong.py "${p%_*}" "${p#*_}" >"s$p"
done
python3 edge.py >e2400_.25
python3 compare.py >compare.txt
