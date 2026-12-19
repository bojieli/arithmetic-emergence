#!/bin/sh
set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
shasum -a 256 -c protocol.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 paths.py > paths.json
python3 spectrum.py > "$tmp/eig"
c++ -std=c++17 -O3 echoes.cpp -o "$tmp/echoes"
"$tmp/echoes" < "$tmp/eig" > echoes.txt
python3 checkpaths.py > checked.txt
python3 inspect_results.py > results.txt
./direct.sh
