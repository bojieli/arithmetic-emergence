#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
k=$1
if [[ $k == 1 ]];then tag=axial;else tag=wide;fi
until [[ -s k${k}rest.sha256 && -s k$k$tag.sha256 ]];do sleep 30;done
shasum -a 256 -c receiver.sha256 k${k}rest.sha256 k$k$tag.sha256
python -B receiver.py "$k"|tee k$k-receivers.log
