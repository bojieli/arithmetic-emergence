#!/bin/bash
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c phase.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
python3 phase.py
clang++ -std=c++17 -O3 -fcx-limited-range phase.cpp -o "$d/run"
python3 -B blocks.py 20 "$d/E" 1 1 energy
for s in 1 4; do
 python3 -B blocks.py 20 "$d/B" 1 $(awk "BEGIN{print 1/$s}")
 "$d/run" 20 "$d/B" "$s" "$d/E" > "phase$s.txt" 2> "energy$s.txt"
done
python3 phased.py > phases.txt
