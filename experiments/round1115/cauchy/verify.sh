#!/bin/sh
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
c++ -std=c++17 -O3 radial.cpp -o "$tmp/radial"
c++ -std=c++17 -O3 audit.cpp -o "$tmp/audit"
"$tmp/radial" 1 .05 1 .25 >"$tmp/coarse.bin"
"$tmp/radial" .5 .0125 1 .25 >"$tmp/half.bin"
"$tmp/radial" .25 .0125 1 .25 >"$tmp/fine.bin"
${PYTHON:-../../round408/clocks/.venv/bin/python} -B verify.py "$tmp"
${PYTHON:-../../round408/clocks/.venv/bin/python} -B jets.py "$tmp"
