#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 escape.sha256
python3 run.py
python3 detune.py > detune.txt
exe=$(mktemp /tmp/affine119.XXXXXX)
trap 'rm -f "$exe"' EXIT
c++ -O3 -std=c++17 escape.cpp -o "$exe"
"$exe" > escape.txt
shasum -a 256 -c replay.sha256
