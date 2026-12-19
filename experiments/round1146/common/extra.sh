#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
wait_inputs(){
 local case=$1 tag=$2;shift 2
 for trace in "$@";do
  until test -s "../../round$trace.npz" && test -s "../../round$trace-modes.npz";do sleep 20;done
 done
 shasum -a 256 -c transfer.sha256 alternative.sha256 intermediate.sha256
 if [[ $tag == axial ]];then
  python -B intermediate.py "$case" rest axial >"$case-$tag.log"
 else
  python -B intermediate.py "$case" rest axial wide >"$case-$tag.log"
 fi
}
wait_inputs half axial 1138/spatial/compact/rest 1138/spatial/compact/axial
wait_inputs middle wide 1148/space/compact/rest 1148/space/compact/axial 1148/space/compact/wide
wait_inputs half wide 1147/wide/compact/wide
