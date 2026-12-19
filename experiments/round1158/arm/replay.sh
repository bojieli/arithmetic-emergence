#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
shasum -a 256 -c frozen.sha256 eval.sha256 k2.sha256
python -B score.py |tee score.log
