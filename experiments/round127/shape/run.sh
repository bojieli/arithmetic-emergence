#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 evolution.sha256 drift.sha256
temp=$(mktemp -d /tmp/r127.XXXXXX)
trap 'rm -rf "$temp"' EXIT
for src in scan evolve; do c++ -O3 -std=c++17 "$src.cpp" -o "$temp/$src"; done
"$temp/scan" > results.txt
"$temp/evolve" > evolve.txt
