#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
COPYFILE_DISABLE=1 tar cf - extract.py |mier-connect ssh cloudml2 -- 'set -e;mkdir -p /dev/shm/arithmetic-r1100;cd /dev/shm/arithmetic-r1100;tar xf -;export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1;python3 extract.py;tar cf - vectors'|tar xf -
