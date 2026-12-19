#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
case=$1;host=$2;run=$3;folder=$4;tag=$5
until test -s "../../round$run/$folder/compact/$tag-centroid.npz";do sleep 30;done
mkdir -p readings
COPYFILE_DISABLE=1 tar cf - readpath.py|mier-connect ssh "$host" -- "set -eu;mkdir -p /dev/shm/r1170path;cd /dev/shm/r1170path;tar xf -;export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1;python3 readpath.py /dev/shm/r$run $case 0.7692307692307693 $tag;tar cf - readings/$case$tag.npz"|tar xf -
shasum -a 256 readings/"$case$tag.npz" >"$case$tag.sha256"
