#!/bin/sh
set -eu
d=$(mktemp -d)
trap 'rm -f "$d/predict"; rmdir "$d"' EXIT
c++ -O3 -std=c++17 predict.cpp -o "$d/predict"
"$d/predict" 256 .1 > refine.txt
