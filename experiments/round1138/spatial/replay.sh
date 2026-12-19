#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
shasum -a 256 -c frozen.sha256 driver.sha256 offset.sha256 sensitivity.sha256
if [[ ! -e archive.sha256 ]];then bash archive.sh;fi
shasum -a 256 -c archive.sha256 >verified.log
python -B validate.py final |tee validation.log
python -B score.py wide |tee results.log
python -B compare.py |tee comparison.log
for mode in coarse fine;do python -B driver.py "$mode" >"$mode-driver.log";done
python -B offset.py coarse fine >offset.log
python -B check.py |tee checks.log
python -B burnin.py >cuts.log
python -B visual.py
