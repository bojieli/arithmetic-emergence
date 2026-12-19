#!/bin/sh
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
export OPENBLAS_NUM_THREADS=1
if [ "${1:-}" = regenerate ]; then
 for q in W M P 414; do
  "$P" -B predict.py "$q" >"solve_$q.txt"
  "$P" -B normalize.py "$q" >"norm_$q.txt"
 done
 "$P" -B long.py 414 >long.txt
 "$P" -B dc.py 414 W M P >dc.txt
 "$P" -B pole.py >pole.txt
else
 for f in freeze step secondary balance;do shasum -a 256 -c "$f.sha256";done
fi
"$P" -B paired.py >comparison.txt
"$P" -B paired.py norm >adjusted.txt
"$P" -B extend.py >extended.txt
"$P" -B step.py >step.txt
"$P" -B lag.py >lag.txt
"$P" -B balance.py >balance.txt
"$P" -B weight.py >weight.txt
"$P" -B alias.py >alias.txt
if [ "${1:-}" = regenerate ];then "$P" -B future.py >future.txt; else shasum -a 256 -c future.sha256;fi
"$P" -B checkfuture.py >checkfuture.txt
