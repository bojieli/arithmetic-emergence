#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
for host in cloudml cloudml2;do
 if [[ $host == cloudml ]];then ref=/dev/shm/r1128;tag=rest;else ref=/tmp/r1128;tag=axial;fi
 if [[ $1 = fine ]];then ref=/dev/shm/r1138;fi
 COPYFILE_DISABLE=1 tar cf - slices.py|mier-connect ssh "$host" -- "set -eu;cd /dev/shm/r1138;tar xf -;export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1;python3 slices.py $ref $1;tar cf - slices/$1$tag.npz"|tar xf -
done
