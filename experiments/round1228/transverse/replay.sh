#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
shasum -a 256 -c protocol.sha256 inputs.sha256
mkdir -p data
python -B solve.py
python -B check.py
shasum -a 256 -c verify.sha256
