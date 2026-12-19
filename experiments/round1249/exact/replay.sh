#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
shasum -a 256 -c protocol.sha256 inputs.sha256
python -B exact.py
python -B check_exact.py
python -B residual.py
python -B stability.py
shasum -a 256 -c outputs.sha256
