#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
case=$1;host=$2;run=$3;tag=$4
mkdir -p readings
COPYFILE_DISABLE=1 tar cf - readpath.py|mier-connect ssh "$host" -- "set -eu;mkdir -p /dev/shm/r1195path;cd /dev/shm/r1195path;tar xf -;export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1;python3 readpath.py /dev/shm/$run $case 0.6666666666666666 $tag;tar cf - readings/$case$tag.npz"|tar xf -
shasum -a 256 readings/"$case$tag.npz" >"$case$tag.sha256"
