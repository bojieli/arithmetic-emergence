#!/bin/bash
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
check(){
 local tag=$1 h=$2 dt=$3
 for s in 32 4 64;do
 "$py" run.py "$s" "$tag" "$h" "$dt" "$((5900+180*s))" 30000
 done
}
pids=()
for tag in mixed weak pure;do
 check "$tag" 2 .125 >"$tag"_space.log & pids+=("$!")
 check "$tag" 4 .0625 >"$tag"_time.log & pids+=("$!")
done
for id in "${pids[@]}";do wait "$id";done
