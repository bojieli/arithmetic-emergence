#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
if [ "${1:-}" = scores ]; then
  shasum -a 256 -c archive.sha256
else
  tmp=$(mktemp -d)
  trap 'rm -rf "$tmp"' EXIT
  sed '/^int main()/,$d' evolve.cpp >"$tmp/cellheader.hpp"
  for name in forecast evolve finite cell; do
    c++ -O3 -std=c++17 -I"$tmp" -I. "$name.cpp" -o "$tmp/$name"
    if [ "$name" = evolve ]; then target=raw; else target=$name; fi
    "$tmp/$name" >"$target.txt"
  done
  python3 hold.py
fi
python3 score.py >summary.log
python3 correction.py >correction.log
(cd ellipse && python3 ../score.py >summary.log && python3 ../correction.py >correction.log)
python3 check.py
