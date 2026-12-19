#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
export PYTHONDONTWRITEBYTECODE=1
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
c++ -std=c++17 -O2 balls.cpp -o "$tmp/balls"
"$tmp/balls" > balls.txt
python3 generate.py
python3 estimate.py > predictions.json
python3 check.py > validation.json
python3 score.py > results.txt
shasum -a 256 -c followup.sha256
python3 bound.py > diagnostics.txt
