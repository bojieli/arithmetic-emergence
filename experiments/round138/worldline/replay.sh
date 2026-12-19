#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT
cp base.cpp build.py run.py split.cpp split.py reference.json inputs.json "$dir/"
(cd "$dir"; python3 build.py && python3 split.py >split.log 2>&1 && python3 run.py > run.log)
for f in wave.cpp split.log run.log results.json; do cmp "$dir/$f" "$f"; done
echo 'Both studies reproduced.'
