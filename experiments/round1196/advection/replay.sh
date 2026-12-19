#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
shasum -a 256 -c frozen.sha256 pred.sha256 odd.sha256
python -B project.py
python -B group.py
python -B predict_delta.py --actual
python -B odd.py --actual |tee odd-results.log
shasum -a 256 -c early.sha256
python -B early_centroid.py --actual |tee early.log
python -B carrier.py --actual
python -B paired.py
