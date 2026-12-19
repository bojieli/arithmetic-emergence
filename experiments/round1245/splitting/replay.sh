#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
shasum -a 256 -c forecast.sha256 control.sha256 inputs.sha256
if [[ ${SOLVE:-0} == 1 ]]; then
 python -B ctrl.py
 python -B refine.py
 python -B track.py
else
 shasum -a 256 -c data.sha256
fi
python -B radial.py
python -B spin.py
python -B score.py
python -B checks.py
shasum -a 256 -c verify.sha256
