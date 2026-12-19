#!/bin/sh
set -eu
cd "$(dirname "$0")"
exe=$(mktemp ./radial.XXXXXXXX)
trap 'rm -f "$exe"' EXIT
c++ -std=c++17 -O3 radial.cpp -o "$exe"
"$exe" .5 .025 1 .25 >rest.bin
test "$(wc -c <rest.bin)" -eq 17641800
