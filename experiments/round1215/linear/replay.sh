#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
shasum -a 256 -c protocol.sha256 launch.sha256 audit.sha256 old.sha256
if [[ ${SOLVE:-0} = 1 ]];then
 bash launch.sh
 python -B refine.py >refine.log
else
 shasum -a 256 -c data.sha256
fi
python -B score.py
python -B compare.py
python -B spectra.py
python -B dispersion.py
python -B verify.py |tee verify.log
