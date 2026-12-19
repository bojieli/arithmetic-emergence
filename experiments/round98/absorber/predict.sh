#!/bin/sh
set -eu
d=$(mktemp -d)
trap 'rm -f "$d/predict"; rmdir "$d"' EXIT
c++ -O3 -std=c++17 predict.cpp -o "$d/predict"
"$d/predict" 128 .002 .005 .01 .02 .05 .1 .2 .5 2 > sweep.txt
