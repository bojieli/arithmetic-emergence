#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
tmp=$(mktemp -d)
c++ -O3 -std=c++17 lattice.cpp -o "$tmp/lattice"
"$tmp/lattice" > lattice.txt
unlink "$tmp/lattice"
rmdir "$tmp"
shasum -a 256 -c transient.sha256
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
tmp=$(mktemp -d)
for file in test transient; do
 c++ -O3 -std=c++17 "$file.cpp" -o "$tmp/test"
 "$tmp/test" > "$file.txt"
done
unlink "$tmp/test"
rmdir "$tmp"
python3 continuum.py > continuum.json
python3 charged.py > charged.txt
./extra.sh
python3 checks.py > summary.txt
cat summary.txt
