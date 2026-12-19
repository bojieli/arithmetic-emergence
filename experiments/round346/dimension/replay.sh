#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
tmp=$(mktemp -d)
trap 'unlink "$tmp/test"; rmdir "$tmp"' EXIT
c++ -O3 -std=c++17 run.cpp -o "$tmp/test"
"$tmp/test" > data.txt
python3 -B check.py > results.txt
