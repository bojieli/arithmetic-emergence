#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
shasum -a 256 -c protocol.sha256 inputs.sha256 scripts.sha256 retune.sha256
python -B prepare.py
if [[ ${SOLVE:-0} == 1 ]]; then
 python -B run.py
 python -B retune.py launch
else
 shasum -a 256 -c data.sha256
fi
python -B score.py
python -B summarize.py
python -B detune.py
python -B retune.py prior
python -B retune.py
python -B verify.py
shasum -a 256 -c outputs.sha256
