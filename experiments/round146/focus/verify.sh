#!/bin/sh
set -eu
cd "$(dirname "$0")"
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT
c++ -O3 -std=c++17 focus.cpp -o "$dir/focus"
for lm in '120 24' '120 36' '180 36'; do
 set -- $lm
 {
 python3 basis.py "$1" "$2"
 for k in 0 .10; do
  echo 0 "$k" 18 -.020 1
  echo 1 "$k" .40 .75 1
  echo 2 "$k" .40 0 1
 done
 } | "$dir/focus" "$1" "$2" 5 1
done > verify.txt
