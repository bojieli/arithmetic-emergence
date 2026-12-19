#!/bin/bash
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
clang++ -O3 -std=c++17 -fcx-limited-range entropy.cpp -o "$d/run"
for n in 10 20;do
python3 -B blocks.py "$n" "$d/B"
"$d/run" "$n" "$d/B" > "data$n.txt"
done
python3 score.py > results.txt
cat results.txt
