#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
c++ -std=c++17 -O3 linear.cpp -o "$tmp/linear"
sed '/^int main(/,$d' ../../round207/echo/cover.cpp > "$tmp/r207.hpp"
c++ -std=c++17 -O3 -I"$tmp" -I../../round207/echo direct.cpp -o "$tmp/direct"
python3 basis.py > "$tmp/spectrum"
"$tmp/linear" 16384 < "$tmp/spectrum" > "$tmp/main"
"$tmp/linear" 8192 control < "$tmp/spectrum" > "$tmp/compare"
"$tmp/direct" > "$tmp/direct.txt"
python3 prepare.py "$tmp"
python3 estimate.py > estimates.json
python3 score.py > results.txt
shasum -a 256 -c large.sha256
c++ -std=c++17 -O3 neutral.cpp -o "$tmp/neutral"
"$tmp/neutral" > neutral.txt
python3 neutral.py > large.txt
shasum -a 256 -c conversion.sha256
"$tmp/direct" half > "$tmp/centered"
python3 convert.py "$tmp" > conversion.json
