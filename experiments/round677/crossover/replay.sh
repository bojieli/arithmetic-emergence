#!/bin/bash
set -eu
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
if [ "${STATIC:-0}" = 1 ];then
 python direct.py >direct.txt
 python extra.py >extra.txt
fi
python wave.py >wave.txt
python cross.py >cross.check
cmp cross.check cross.txt
python score.py >score.txt
python ablate.py >ablate.txt
python split.py >split.txt
