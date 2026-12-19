#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
shasum -a 256 -c freeze.sha256 code.sha256 causal.sha256 launch.sha256
shasum -a 256 -c raw.sha256 acquired.sha256 delayed.sha256 >input.log
python -B scan.py >summary.txt
python -B secondary.py >secondary.txt
python -B fixed.py >fixed.txt
python -B verify.py |tee verified.txt
