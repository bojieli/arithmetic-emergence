#!/bin/sh
set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
shasum -a 256 -c protocol.sha256 equal.sha256
python3 spectrum.py
python3 equal.py
shasum -a 256 -c replay.sha256
