#!/bin/bash
set -euo pipefail
pids=''
for row in "$@";do
 (
 host="cloudml${row%:*}";id=${row#*:}
 tar cf - compact.py drift.py |mier-connect ssh "$host" -- "cd /public-tools/r707;tar xf -;export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1;python3 drift.py ${id}_*.npz;tar cf - drift_${id}_*.npz" |tar xf -
 ) &
 pids="$pids $!"
done
for pid in $pids;do wait "$pid";done
