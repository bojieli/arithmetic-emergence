#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
tmp=$(mktemp -d)
c++ -O3 -std=c++17 source.cpp -o "$tmp/run"
"$tmp/run" > data.txt
"$tmp/run" extra > extra.txt
unlink "$tmp/run"
rmdir "$tmp"
python3 checks.py > checks.txt
