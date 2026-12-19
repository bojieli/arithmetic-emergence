#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
shasum -a 256 -c protocol.sha256 inputs.sha256
mkdir -p data
python -B timeit3.py
python -B taper.py
python -B energy.py
python -B verify.py
shasum -a 256 -c verify.sha256
