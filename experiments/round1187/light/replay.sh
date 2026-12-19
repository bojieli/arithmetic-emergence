#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
shasum -a 256 -c audit.sha256 frozen.sha256 observer.sha256 axial.sha256 k1rest.sha256 k1axial.sha256
python -B nominal.py |tee nominal.log
python -B receiver.py 1 |tee k1-receivers.log
python -B diagnostic.py 1 |tee diagnostic1.log
python -B certify.py 1 |tee verified.log
