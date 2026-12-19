#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
until [[ -s ../heavy/compact/heavy-modes.npz ]];do sleep 30;done
if [[ ! -s k2heavy.sha256 ]];then bash path.sh k2 cloudml r1182 heavy;fi
shasum -a 256 -c observer.sha256 k2rest.sha256 k2heavy.sha256
python -B receiver.py 2|tee k2-receivers.log
python -B diagnostic.py 2|tee diagnostic2.log
python -B certify.py 2 |tee verified2.log
