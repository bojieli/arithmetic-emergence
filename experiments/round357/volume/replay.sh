#!/bin/bash
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 follow.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
clang++ -std=c++17 -O3 -fcx-limited-range volume.cpp -o "$d/run"
for n in 10 20 30; do
 python3 -B blocks.py "$n" "$d/B"
 "$d/run" "$n" "$d/B" > "data$n.txt"
done
python3 score.py > results.txt
