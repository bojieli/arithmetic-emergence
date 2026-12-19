#!/bin/sh
set -eu
cd "$(dirname "$0")"
py=../../round408/clocks/.venv/bin/python
tmp=$(mktemp -d)
"$py" walk.py >walk.txt
"$py" prepare.py >"$tmp/input"
clang++ -std=c++17 -O3 -fno-fast-math -ffp-contract=off certify.cpp -o "$tmp/certify"
"$tmp/certify" <"$tmp/input" >log.txt
tail -1 log.txt
tail -7 walk.txt
"$py" shifts.py >shifts.txt
"$py" unrestricted.py >"$tmp/third"
clang++ -std=c++17 -O3 -fno-fast-math -ffp-contract=off fractional.cpp -o "$tmp/fractional"
"$tmp/fractional" <"$tmp/third" >fractional.log
tail -1 fractional.log
