#!/bin/sh
set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
shasum -a 256 -c protocol.sha256
python3 -B checks.py > checks.txt
python3 -B unequal.py > unequal.txt
python3 -B variation.py > variation.txt
shasum -a 256 -c output.sha256
