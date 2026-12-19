#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python3}
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
for p in extras references; do shasum -a 256 -c "$p.sha256"; done
"$py" restcheck.py >restcheck.log
"$py" joint.py >joint.log
