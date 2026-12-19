#!/bin/bash
set -eu
cd "$(dirname "$0")"
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
python3 reverse.py
clang++ -std=c++17 -O3 -fcx-limited-range reverse.cpp -o "$d/inv"
python3 -B blocks.py 20 "$d/B"
"$d/inv" 20 "$d/B" > turn.txt 2> errors.txt
python3 turns.py > turnscore.txt
