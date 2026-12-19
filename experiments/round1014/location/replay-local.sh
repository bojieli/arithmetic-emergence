#!/bin/sh
set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
p=${PYTHON:-../../round408/clocks/.venv/bin/python}
shasum -c final.sha256
for m in match paired score volume;do "$p" -B "$m.py" >"$m-replay.log"; done
for m in paired score volume;do cmp "$m.log" "$m-replay.log";done
(cd ../../round1023/self; shasum -c freeze.sha256; "$p" -B compare.py)>self-replay.log
(cd ../../round1030/moving;shasum -c method.sha256; (cd ../../round1027/rate && shasum -c freeze.sha256); "$p" -B apply.py)>moving-replay.log
if [ "${1:-}" = full ];then
  (cd ../../round1023/self; "$p" -B model.py)>forecast-replay.log
fi
cmp ../../round1023/self/forecast.txt forecast-replay.log
"$p" -B summary.py >summary.log
