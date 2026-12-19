#!/bin/sh
set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
shasum -a 256 -c protocol.sha256
python3 -B run.py > checks.txt
python3 -B experiment.py > convergence.txt
shasum -a 256 -c output.sha256
