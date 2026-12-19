#!/bin/sh
set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
shasum -a 256 -c protocol.sha256
if [ "${1:-full}" = full ]; then
 ./simulate.sh
 ./shadow.sh
fi
python3 -B score.py > score.txt
python3 -B late.py > late.txt
shasum -a 256 -c outputs.sha256
