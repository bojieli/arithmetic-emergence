#!/bin/sh
set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
shasum -a 256 -c protocol.sha256 fourth.sha256
python3 finite.py
python3 modes.py
python3 info.py
python3 fourth.py
python3 quotient.py
shasum -a 256 -c replay.sha256
