#!/bin/sh
set -eu
d=$(mktemp -d)
trap 'rm -f "$d/predict" "$d/predict.cpp"; rmdir "$d"' EXIT
sed -e 's/t<=904/t<=1808/' -e 's/Z0.loc\[i\]-.01112329663974805\*dt\*t/Z0.loc[i]/' -e 's/;test(n,2,35,48,60,92);test(n,2,22,33,39,58);/;/' predict.cpp > "$d/predict.cpp"
c++ -O3 -std=c++17 "$d/predict.cpp" -o "$d/predict"
"$d/predict" 128 .02 .05 .1 > duration.txt
