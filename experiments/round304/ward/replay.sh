#!/bin/sh
set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
shasum -a 256 -c protocol.sha256
python3 -B sweep.py > summary.txt
python3 -B independent.py > independent.txt
python3 -B rank.py > rank.txt
shasum -a 256 -c output.sha256
