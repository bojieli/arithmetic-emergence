#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
if [[ $1 = both ]];then
 until [[ -s both-verified.log && -s ../../round1152/axial/compact/axial-centroid.npz ]];do sleep 30;done
else
 for path in pair/compact/axial pair/compact/rest wide/compact/wide;do
  until [[ -s ../../round1161/$path-centroid.npz ]];do sleep 30;done
 done
fi
shasum -a 256 -c slow.sha256 slow1.sha256
bash extra.sh "$1"
shasum -a 256 readings/"$1"*.npz >"slow-$1.sha256"
python -B slow.py "$1" |tee "slow-$1.log"
