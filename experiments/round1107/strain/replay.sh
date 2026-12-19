#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
py=${PYTHON:-../../round408/clocks/.venv/bin/python3}
for p in frozen scorer correction reference measurements;do shasum -a 256 -c "$p.sha256";done
"$py" score.py >results.log
"$py" initial.py >initial.log
"$py" shapes.py >shapes.log
