#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c prediction.sha256
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT
c++ -O3 -std=c++17 strict.cpp -o "$dir/strict"
c++ -O3 -std=c++17 timing.cpp -o "$dir/timing"
> predict.txt
for lm in '120 24' '120 36' '180 36'; do
 set -- $lm
 python3 basis.py "$1" "$2" --strict > "$dir/basis"
 "$dir/timing" "$1" "$2" .40 .75 1 < "$dir/basis" > "$dir/trace"
 values='.05 .10 .15 .20'
 if [ "$2" = '24' ]; then values="$values .25 .30 .35"; fi
 {
 cat "$dir/basis"
 for k in $values; do echo "$k" .40 .75 .90; done
 } | "$dir/strict" "$1" "$2" 1 1 > "$dir/ball"
 for k in $values; do
  python3 timing.py "$k" < "$dir/trace" | python3 -c 'import json,sys;x=json.load(sys.stdin)[0]; b=next(k for k in x if k.startswith("0."));print(x["max_rel_error"],x[b]["min_step"],x[b]["min_over_max"])'
 done > "$dir/age"
 paste "$dir/ball" "$dir/age" >> predict.txt
done
