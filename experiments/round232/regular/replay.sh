#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
shasum -a 256 -c protocol.sha256
shasum -a 256 -c pair.sha256
python3 enumerate_graphs.py > census.json
tmp=$(mktemp -d)
c++ -O3 -std=c++17 field.cpp -o "$tmp/test"
"$tmp/test" > field.txt
unlink "$tmp/test"
rmdir "$tmp"
python3 pair.py > pair.txt
python3 pair_bound.py > certificate.txt
