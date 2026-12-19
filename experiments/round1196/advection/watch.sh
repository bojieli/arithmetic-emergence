#!/bin/bash
set -eu
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
until [[ -s ../../round1194/light/verified.log ]];do sleep 25;done
python -B - <<'PY'
from early_centroid import *
from predict_delta import *
from odd import *
import project
r=1194
d=data(r)
print('R1194',stats(obs(r)),stats(tau+obs(r)-obs(1185)),slope(d['direct']))
PY
until [[ -s ../../round1195/light/verified.log ]];do sleep 25;done
bash replay.sh >replay.log
cat factorial.csv
