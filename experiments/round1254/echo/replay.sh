#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
shasum -a 256 -c protocol.sha256 run.sha256 scripts.sha256
if [[ ${SOLVE:-0} == 1 ]]; then
 python -B run.py
else
 shasum -a 256 -c data.sha256
fi
python -B score.py
python -B verify.py
shasum -a 256 -c verify.sha256
