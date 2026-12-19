#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
tmp=$(mktemp -d /tmp/r133.XXXXXX)
trap 'rm -rf "$tmp"' EXIT
for f in continuum lattice; do
  c++ -std=c++17 -O3 "$f.cpp" -o "$tmp/$f"
  "$tmp/$f" > "$f.txt"
done
python3 check.py
shasum -a 256 -c output.sha256
