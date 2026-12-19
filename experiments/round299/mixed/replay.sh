#!/bin/sh
set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
shasum -a 256 -c protocol.sha256
python3 -B panelcheck.py > panelcheck.txt
python3 -B soft.py
python3 -B variational.py > variational.txt
python3 -B dispersion.py > vertex.txt
python3 -B evolve.py > evolve.txt
shasum -a 256 -c output.sha256
