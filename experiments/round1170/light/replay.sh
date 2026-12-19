#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
shasum -a 256 -c forecast.sha256 audit.sha256 receiver.sha256 frozen.sha256 axial.sha256
python -B forecast.py >replay-forecast.log
if [[ -s ../rest/rest.archive ]];then bash wait.sh;fi
for k in 1 2;do
 if [[ -s k${k}rest.sha256 ]];then bash receive.sh "$k";python -B certify.py "$k";fi
done
