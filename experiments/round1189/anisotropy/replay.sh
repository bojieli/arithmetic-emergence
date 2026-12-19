#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
shasum -a 256 -c frozen.sha256 high.sha256 limit.sha256 low.sha256 higher.sha256 preobs.sha256 higher-forecast.sha256
if [[ ${SOLVE:-0} = 1 ]];then
 bash launch.sh
 for v in high limit higher;do
  clang++ -std=c++17 -O3 -ffast-math -mcpu=native "$v.cpp" -o "$v"
  python -B "$v.py"
 done
fi
python -B check.py --actual|tee panel.log
python -B paths_all.py
python -B audit.py >audit.log
shasum -a 256 -c observed.sha256
