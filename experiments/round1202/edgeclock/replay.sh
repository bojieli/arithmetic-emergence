#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
shasum -a 256 -c protocol.sha256 frozen.sha256 linear.sha256 verify.sha256
if [[ ${SOLVE:-0} == 1 ]];then
 mkdir -p data
 if [[ -e data/h1_A1_0_0_8.npz ]];then
  echo "Full integration needs an empty data directory. Run in a fresh copy without saved data."
  exit 1
 fi
 bash launch.sh
 python -B - <<'PY'
from launch import *
with ThreadPoolExecutor(4) as pool:list(pool.map(group,[(j,.015625,m,8) for j in (3,4) for m in (0,1)]))
PY
 python -B denser.py
 python -B edgecheck.py |tee edgecheck.log
 python -B leading.py
else
 shasum -a 256 -c history.sha256
fi
python -B free.py
python -B wide.py |tee wide.log
python -B verify.py
