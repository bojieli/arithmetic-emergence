#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c strict.sha256
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT
c++ -O3 -std=c++17 strict.cpp -o "$dir/strict"
for lm in '120 24' '120 36' '180 36'; do
 set -- $lm
 {
 python3 basis.py "$1" "$2" --strict
 for k in 0 .10; do
  for a in 0 .54 .90 1.20; do echo "$k" .40 .75 "$a"; done
 done
 } | "$dir/strict" "$1" "$2"
done > strict.txt
