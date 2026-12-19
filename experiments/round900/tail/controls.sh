#!/bin/bash
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
lane(){
 local r=$1 w=$2 m=$3 h=$4 d=$5 tag=$6
 shift 6
 for s in "$@";do
  "$py" run.py "$r" "$w" 30000 "$m" "$s" "$tag" "$h" "$d" "$((5900+180*s))"
 done
}
pids=()
for r in 100 240 480 -160;do
 lane "$r" 40 145 4 .125 mixed 1 4 32 64 & pids+=("$!")
done
for id in "${pids[@]}";do wait "$id";done
pids=()
for tag in mixed pure weak;do
 lane 160 40 145 2 .125 "$tag" 4 32 64 & pids+=("$!")
 lane 160 40 145 4 .0625 "$tag" 4 32 64 & pids+=("$!")
done
lane 160 40 300 4 .125 mixed 4 32 64 & pids+=("$!")
lane 160 120 145 4 .125 mixed 4 32 64 & pids+=("$!")
for id in "${pids[@]}";do wait "$id";done
