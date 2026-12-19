#!/bin/bash
set -euo pipefail
probe(){
 host=$1;caseid=$2
 tar cf - score.py forecast.txt | mier-connect ssh "$host" -- "cd /public-tools/r703;tar xf -;export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1;tail -n 3 *.log >&2;python3 score.py ${caseid}_*.raw" >"$caseid.tmp"
 mv "$caseid.tmp" "$caseid.score"
}
pids=''
for row in 2:lo1 3:lo2 4:hi1 5:hi2;do
 probe "cloudml${row%:*}" "${row#*:}" &
 pids="$pids $!"
done
for pid in $pids;do wait "$pid";done
cat lo1.score lo2.score hi1.score hi2.score
