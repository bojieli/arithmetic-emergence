#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
k=$1
wait_traces(){
 for name in "$@";do
  until [[ -f "$name.npz" && -f "$name-modes.npz" ]];do sleep 30;done
 done
}
if [[ "$k" == 1 ]];then
 wait_traces ../../round1141/space/compact/rest ../../round1141/space/compact/axial
else
 wait_traces ../../round1142/spatial/compact/rest ../../round1158/arm/compact/k2
fi
shasum -a 256 -c scoring.sha256
python -B factorial.py "$k" >"k$k-forecast.log"
shasum -a 256 k"$k"-forecast*.csv k"$k"-forecast.log >"k$k-forecast.sha256"
date
cat "k$k-forecast.log"
if [[ "$k" == 1 ]];then
 wait_traces ../../round1155/joint/compact/rest ./compact/k1
else
 wait_traces ../../round1149/joint/compact/rest ./compact/k2
fi
shasum -a 256 -c scoring.sha256 "k$k-forecast.sha256"
python -B factorial.py "$k" >"k$k-actual.log"
date
cat "k$k-actual.log"
