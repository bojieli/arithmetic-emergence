#!/bin/bash
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
further(){
 local tag=$1
 shift
 for s in "$@"; do
 "$py" run.py "$s" "$tag" 4 .125 "$((5900+180*s))" 30000
 done
}
further weak 64 96 48 >weak_extended.log & w=$!
further mixed 64 48 >mixed_extended.log & m=$!
further pure 64 48 >pure_extended.log & p=$!
wait "$w"
wait "$m"
wait "$p"
