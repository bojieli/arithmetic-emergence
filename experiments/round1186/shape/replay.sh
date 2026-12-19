#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
shasum -a 256 -c frozen.sha256 forecast.sha256 matched.sha256 score.sha256 early.sha256
if [[ ${SOLVE:-0} = 1 ]];then
 bash radial.sh
 python -B matched.py >replay-matched.log
fi
clang++ -std=c++17 -O3 -mcpu=native -ffast-math slices.cpp -o slices
for r in 1174 1182 1185 1187;do
 for k in 1 2;do
  if [[ -s $r-$k.npz ]];then bash wait.sh "$r" "$k";fi
 done
done
python -B delayed.py
python -B summary.py
