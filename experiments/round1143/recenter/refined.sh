#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
get(){
 local host=$1 src=$2 mode=$3
 until [[ -s ../../round$src/wide/compact/rest-centroid.npz && -s ../../round$src/wide/compact/wide-centroid.npz ]];do sleep 30;done
 COPYFILE_DISABLE=1 tar cf - refined.py |mier-connect ssh "$host" -- "set -eu;mkdir -p /dev/shm/r1143;cd /dev/shm/r1143;tar xf -;export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1;python3 refined.py /dev/shm/r$src $mode rest wide;tar cf - readings/$mode*.npz" |tar xf -
 shasum -a 256 readings/"$mode"*.npz >"$mode.sha256"
 python -B analyze.py "$mode" >"$mode.log"
 python -B late.py "$mode" >"$mode-late.log"
 python -B verify.py "$mode" |tee "$mode-verified.log"
}
get cloudml 1147 half
get cloudml2 1150 both
