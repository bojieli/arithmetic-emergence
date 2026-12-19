#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
shasum -a 256 -c frozen.sha256 scoring.sha256
for k in 1 2;do
 if [[ -s k$k-forecast.sha256 ]];then
  shasum -a 256 -c k"$k"-forecast.sha256
  if [[ -s k$k-actual.log ]];then
   shasum -a 256 -c k"$k".sha256
   python -B factorial.py "$k" --actual |tee k"$k"-actual.log
  fi
  python -B verify.py "$k"
 fi
done
