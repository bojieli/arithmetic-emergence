#!/bin/sh
set -eu
cd "$(dirname "$0")"
if command -v sha256sum >/dev/null;then sha256sum -c SHA256SUMS;else shasum -a 256 -c SHA256SUMS;fi
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp *.py *.cpp raw.txt "$tmp"/
cd "$tmp"
if test "${FULL:-0}" = 1;then
  ${CXX:-c++} -std=c++17 -O3 point.cpp -o point
  ./point >raw.txt
fi
python3 theorem.py
python3 hidden.py
python3 score.py
