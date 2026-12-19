#!/bin/bash
set -euo pipefail
probe(){
 host=$1;caseid=$2
 tar cf - score.py forecast.txt archive.py | mier-connect ssh "$host" -- "cd /public-tools/r703;tar xf -;export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1;python3 archive.py ${caseid}_*.raw;tar cf - ${caseid}_*.npz" |tar xf -
}
pids=''
for row in 2:lo1 3:lo2 4:hi1 5:hi2;do
 probe "cloudml${row%:*}" "${row#*:}" &
 pids="$pids $!"
done
for pid in $pids;do wait "$pid";done
