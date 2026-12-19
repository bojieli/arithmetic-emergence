#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c timing.sha256
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT
c++ -O3 -std=c++17 timing.cpp -o "$dir/timing"
for lm in '120 24' '120 36' '180 36'; do
 set -- $lm
 python3 basis.py "$1" "$2" --strict > "$dir/basis"
 "$dir/timing" "$1" "$2" < "$dir/basis" > "$dir/trace"
 python3 timing.py < "$dir/trace" > "timing-$1-$2.json"
done
