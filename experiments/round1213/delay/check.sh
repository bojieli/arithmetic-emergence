#!/bin/bash
set -eu
sed 's/next=eval(time,false/next=eval(step*dt<=delay?0:time,false/' delay.cpp >onset.cpp
clang++ -O3 -std=c++17 -mcpu=native onset.cpp -o onset
for h in 0.25 0.125; do
 ./onset 1 12 1 $h 4 1 128 96 1 1 64 >data/check$h.dat
done
../../round408/clocks/.venv/bin/python check.py >check.log
