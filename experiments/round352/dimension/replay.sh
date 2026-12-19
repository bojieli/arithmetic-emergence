#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
tmp=$(mktemp -d)
trap 'unlink "$tmp/density"; rmdir "$tmp"' EXIT
c++ -O3 -std=c++17 density.cpp -o "$tmp/density"
"$tmp/density" > high.txt
python3 -B study.py > results.txt
python3 -B verify.py > checks.txt
python3 -B pairs.py > pairs.txt
