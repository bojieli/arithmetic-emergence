#!/bin/sh
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
shasum -a 256 -c alternate.sha256
tmpdir=$(mktemp -d)
trap 'rm -rf "$tmpdir"' EXIT
c++ -std=c++17 -O3 cone.cpp -o "$tmpdir/solver"
../../round408/clocks/.venv/bin/python -B alternate.py "$tmpdir/solver" > alternate.log
tail -5 alternate.log
../../round408/clocks/.venv/bin/python -B alternate_omit.py >>alternate.log
tail -1 alternate.log
shasum -a 256 ../../round1093/compute/altscores.csv ../../round1093/compute/alt/?_main.npy alternate_omit.py alternate_observer.csv alternate_joint.csv alternate_omit.csv >alternate_results.sha256
