#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
python3 speed.py > speed.json
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT
c++ -std=c++17 -O3 propagate.cpp -o "$dir/propagate"
VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 nodes.py > "$dir/nodes"
"$dir/propagate" < "$dir/nodes" > center.txt 2> check.txt
c++ -std=c++17 -O3 direct.cpp -o "$dir/direct"
"$dir/direct" > direct.txt
python3 summarize.py > response.json
./enclose.sh
