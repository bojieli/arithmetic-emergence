#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python3}
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 
shasum -a 256 -c frozen.sha256
shasum -a 256 -c data.sha256
shasum -a 256 -c score.sha256
"$py" forecast_check.py >launch_check.log
"$py" nominal.py >results.log
"$py" diagnostics.py >diagnostics.log
"$py" timing.py >timing.log
"$py" paired.py >paired.log
