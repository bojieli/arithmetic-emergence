#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
shasum -a 256 -c protocol.sha256 born.sha256 scripts.sha256
python -B solve.py
python -B check.py
python -B born.py
python -B verify.py
shasum -a 256 -c tables.sha256
