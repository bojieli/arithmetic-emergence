#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python3}
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 
shasum -a 256 -c frozen.sha256
shasum -a 256 -c data.sha256
for h in rest early forecast;do shasum -a 256 -c "$h.sha256";done
"$py" joint.py >results.log
