#!/bin/sh
set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
shasum -a 256 -c protocol.sha256 tensor.sha256
python3 pairs.py
python3 balance.py
python3 direct.py
python3 tensor.py
python3 magnetic.py
python3 closure.py
shasum -a 256 -c replay.sha256
