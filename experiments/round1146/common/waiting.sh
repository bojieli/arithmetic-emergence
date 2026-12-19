#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
wait_inputs(){
 local case=$1
 shift
 for trace in "$@";do
  until test -s "../../round$trace.npz" && test -s "../../round$trace-modes.npz";do sleep 30;done
 done
 shasum -a 256 -c transfer.sha256 alternative.sha256 space.sha256
 python -B spatial.py "$case" |tee "$case.log"
}
wait_inputs space 1138/spatial/compact/rest 1138/spatial/compact/axial
wait_inputs long 1147/wide/compact/rest 1147/wide/compact/wide
wait_inputs joint 1150/wide/compact/rest 1150/wide/compact/wide 1152/axial/compact/axial
