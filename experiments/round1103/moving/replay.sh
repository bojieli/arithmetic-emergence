#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
py=${PYTHON:-../../round408/clocks/.venv/bin/python3}
for p in frozen launch extra follow transfer scaling;do shasum -a 256 -c "$p.sha256";done
"$py" analytic.py >analytic.log
"$py" score.py >results.log
"$py" track.py >track.log
"$py" centerscore.py >centers.log
"$py" freecheck.py >freecheck.log
"$py" check.py >validation.log
"$py" scaling.py >scaling.log
