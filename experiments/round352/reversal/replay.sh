#!/bin/bash
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 follow.sha256
python3 create.py
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
c++ -O3 -std=c++17 experiment.cpp -o "$d/test"
for h in .5 .25; do
for kind in {0..12}; do
"$d/test" common 1 1800 "$h" 1280 .8 1 0 "$kind" > "$d/$h-$kind"
done
done
cat "$d"/.*-* > traces.txt
python3 score.py > results.txt
