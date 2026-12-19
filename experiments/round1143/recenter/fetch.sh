#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
fetch(){
 local host=$1 dir=$2 mode=$3 args=$4
 COPYFILE_DISABLE=1 tar cf - extract.py |mier-connect ssh "$host" -- "set -eu;mkdir -p /dev/shm/r1143;cd /dev/shm/r1143;tar xf -;export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1;python3 extract.py $dir $mode $args;tar cf - readings/$mode*.npz" |tar xf -
}
if [[ $1 == base ]];then
 fetch cloudml /dev/shm/r1128 base rest
 fetch cloudml2 /tmp/r1132 base wide
else
 fetch cloudml2 /dev/shm/r1140 fine 'rest wide'
fi
