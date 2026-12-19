#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
for f in axial.archive ../rest/rest.archive ../../round1156/refine/k1.archive ../../round1155/joint/compact/rest-modes.npz;do
 until test -s "$f";do sleep 30;done
done
shasum -a 256 -c axial.sha256 forecast.sha256 audit.sha256
python -B score.py|tee score.log
