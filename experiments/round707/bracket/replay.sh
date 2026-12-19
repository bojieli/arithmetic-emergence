#!/bin/bash
set -eu
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
shasum -a 256 -c manifest.sha256
if [ "${PREPARE:-0}" = 1 ];then
 python port.py
 python prepare.py >prepare.txt
 cmp forecast.txt forecast.replay
fi
if [ "${PILOT:-0}" = 1 ];then
 clang++ -x c++ -std=c++17 -O3 run.cu -o cpu
 ./cpu .05 20 1 pilot.raw <a.bin
 python - <<'PY'
import numpy as np
x=np.fromfile('pilot.raw',complex).reshape(2,148)
assert np.allclose(x[0,1:3],2**-.5) and abs(x[0,0])<1e-10
PY
fi
if [ "${STATIC:-0}" = 1 ];then
 python discrete.py >discrete.txt
 python ends.py >ends.txt
fi
if [ "${REMOTE:-0}" = 1 ];then bash fetch.sh; bash drift.sh 2:a 3:b 4:c :d; bash local.sh 2:a 3:b 4:c :d;fi
python step.py |cmp - step.txt
python endcheck.py >endcheck.txt
python compact.py >results.txt
python test.py >test.txt
python verify.py >verify.txt
python sensitivity.py >sensitivity.txt
python driftcheck.py >drift.txt
python fitcheck.py >fit.txt
cat verify.txt
