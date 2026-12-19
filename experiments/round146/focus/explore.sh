#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT
c++ -O3 -std=c++17 focus.cpp -o "$dir/focus"
{
python3 basis.py 120 24
for s in 6 12 18; do
for b in -.015 -.020 -.025; do
 echo 0 0 "$s" "$b" 0
done
done
for s in .20 .30 .40 .50 .65; do
for m in .55 .75 .95 1.15 1.35; do
 echo 1 0 "$s" "$m" 0
done
echo 2 0 "$s" 0 0
done
} | "$dir/focus" 120 24 10 10 > screen.txt
