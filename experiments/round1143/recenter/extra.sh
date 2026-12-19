#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
get(){
 local host=$1 path=$2 mode=$3 h=$4;shift 4
 COPYFILE_DISABLE=1 tar cf - moving.py |mier-connect ssh "$host" -- "set -eu; mkdir -p /dev/shm/r1143;cd /dev/shm/r1143;tar xf -;export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1;python3 moving.py $path $mode $h $*;tar cf - readings/$mode*.npz" |tar xf -
}
if [[ $1 = first ]];then
 get cloudml2 /dev/shm/r1138 half .5 axial
 get cloudml3 /dev/shm/r1148 middle .6666666666666666 rest axial wide
 get cloudml2 /dev/shm/r1140 fine 1 axial
 get cloudml2 /tmp/r1128 base 1 axial
elif [[ $1 = both ]];then
 get cloudml2 /dev/shm/r1152 both .5 axial
else
 get cloudml2 /dev/shm/r1161 midtime .6666666666666666 rest axial
 get cloudml3 /dev/shm/r1161 midtime .6666666666666666 wide
fi
