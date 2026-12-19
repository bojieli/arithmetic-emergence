#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 follow.sha256 long.sha256
temp=$(mktemp -d /tmp/r126.XXXXXX)
trap 'rm -rf "$temp"' EXIT
python3 profiles.py
c++ -O3 -std=c++17 evolve.cpp -o "$temp/evolve"
"$temp/evolve" > traces.txt
python3 summarize.py
python3 extend.py
shasum -a 256 -c output.sha256
