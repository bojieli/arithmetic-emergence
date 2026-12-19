#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
until [[ -s 1150.sha256 ]];do sleep 30;done
shasum -a 256 -c 1150.sha256 transfer.sha256
python -B finer.py |tee time.log
