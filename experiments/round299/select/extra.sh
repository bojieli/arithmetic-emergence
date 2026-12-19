#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c followup.sha256
tmp=$(mktemp -d)
c++ -O3 -std=c++17 lattice.cpp -o "$tmp/test"
"$tmp/test" more > extra.txt
unlink "$tmp/test"
rmdir "$tmp"
