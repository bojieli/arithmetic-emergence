#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
shasum -a 256 -c protocol.sha256 local.sha256 duration.sha256 limit.sha256 commutator.sha256
python3 acquire.py
python3 commutator.py
python3 run.py
python3 controls.py
python3 duration.py
python3 limit.py
python3 certify.py
shasum -a 256 -c replay.sha256
