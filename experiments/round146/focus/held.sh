#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c held.sha256
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT
c++ -O3 -std=c++17 strict.cpp -o "$dir/strict"
c++ -O3 -std=c++17 timing.cpp -o "$dir/timing"
python3 basis.py 120 24 --strict > "$dir/basis"
"$dir/timing" 120 24 < "$dir/basis" > "$dir/trace"
for k in .05 .15 .20; do
 python3 timing.py "$k" < "$dir/trace" > "held-$k.json"
done
{
cat "$dir/basis"
for k in 0 .05 .10 .15 .20; do echo "$k" .40 .75 .90; done
} | "$dir/strict" 120 24 > held.txt
