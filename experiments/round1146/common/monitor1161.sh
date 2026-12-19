#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
for path in pair/compact/axial pair/compact/rest wide/compact/wide;do
 until [[ -s ../../round1161/$path.npz && -s ../../round1161/$path-modes.npz ]];do sleep 30;done
done
shasum -a 256 -c midtime.sha256 refit.sha256 origins.sha256 transfer.sha256
python -B midtime.py >refit-midtime.log
if grep -q 'midtime 1 500 .* gaps 0' refit-midtime.log;then python -B midcheck.py midtime >check-midtime.log;fi
tail -6 refit-midtime.log
