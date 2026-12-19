#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
shasum -a 256 -c frozen.sha256 transfer.sha256 all.sha256
python -B evalz.py >replay-search.log
python -B transfer.py 1141 1142 1147 >controls.log
python -B enclose.py >bounds.log
python -B check.py >check.log
if [[ -s 1150.sha256 ]];then bash wait.sh;fi
