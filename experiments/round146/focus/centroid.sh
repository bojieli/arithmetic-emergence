#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c centroid.sha256
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT
c++ -O3 -std=c++17 centroid.cpp -o "$dir/centroid"
python3 basis.py 120 24 --strict > "$dir/basis"
"$dir/centroid" < "$dir/basis" > "$dir/trace"
python3 centroid.py < "$dir/trace" > centroid.json
c++ -O3 -std=c++17 strict.cpp -o "$dir/strict"
for lm in '120 24' '120 36' '180 36'; do
 set -- $lm
 {
 python3 basis.py "$1" "$2" --strict
 for k in 0 .05 .10 .15 .20; do echo "$k" .40 .75 .90; done
 } | "$dir/strict" "$1" "$2" 1
done > centroid-ball.txt
