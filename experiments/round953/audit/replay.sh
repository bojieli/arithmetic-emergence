#!/bin/sh
set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
py=../../round408/clocks/.venv/bin/python
tmp=$(mktemp -d)
"$py" words.py >prep.txt
clang++ -std=c++17 -O3 -ffp-contract=off -fno-fast-math certify.cpp -o "$tmp"/certify
"$tmp"/certify <list.txt >log.txt
"$py" cross.py >cross.txt
tail -1 log.txt
tail -7 cross.txt
mv words.txt list.txt "$tmp/"
