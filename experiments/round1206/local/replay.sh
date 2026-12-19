#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
shasum -a 256 -c protocol.sha256 launch.sha256 checks.sha256
if [[ ${SOLVE:-0} == 1 ]];then
 bash launch.sh
 python -B dense.py
else
 shasum -a 256 -c history.sha256
fi
python -B score.py
python -B free.py
python -B check.py | tee check.log
