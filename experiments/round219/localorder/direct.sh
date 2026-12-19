#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c direct.sha256
tmp=$(mktemp -d)
python3 adapt.py > "$tmp/field.cpp"
: > direct.txt
for m in 1 2 5 10; do
 c++ -O3 -std=c++17 -I../../round217/nine -DMOD="$m" "$tmp/field.cpp" -o "$tmp/driver"
 "$tmp/driver" >> direct.txt
done
unlink "$tmp/driver"
unlink "$tmp/field.cpp"
rmdir "$tmp"
python3 direct.py > transfer.txt
