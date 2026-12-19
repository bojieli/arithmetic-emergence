#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
shasum -a 256 -c protocol.sha256 launch.sha256 blind.sha256 old.sha256
if [[ ${SOLVE:-0} == 1 ]]; then
  bash launch.sh
  clang++ -O3 -std=c++17 -ffast-math -mcpu=native ../../round1219/wave/wave.cpp -o wave
  python -B signed.py solve
else
  shasum -a 256 -c history.sha256
fi
python -B predict.py
python -B compare.py
python -B verify.py
shasum -a 256 -c checks.sha256
