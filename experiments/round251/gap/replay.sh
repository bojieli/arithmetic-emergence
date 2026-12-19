#!/bin/sh
set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
shasum -a 256 -c protocol.sha256
python3 -B certify.py > certificates.txt
python3 -B tests.py > tests.txt
python3 -B mixed.py > mixed.txt
shasum -a 256 -c output.sha256
