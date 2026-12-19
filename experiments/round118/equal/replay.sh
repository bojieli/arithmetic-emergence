#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
shasum -a 256 -c protocol.sha256 resonance.sha256 limit.sha256
python3 proof.py
python3 resonance.py
python3 limit.py
python3 scan.py
python3 hessian.py
shasum -a 256 -c replay.sha256
