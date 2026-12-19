#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
k=$1
if [[ $k == 1 ]];then host=cloudml2;tag=axial;folder=.;else host=cloudml;tag=heavy;folder=../heavy;fi
until [[ -s $folder/compact/$tag-modes.npz ]];do sleep 30;done
shasum -a 256 -c detectors.sha256 k${k}rest.sha256
bash path.sh k$k "$host" r1174 "$tag"
python -B receiver.py "$k"|tee k$k-receivers.log
