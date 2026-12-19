#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
for host in cloudml cloudml2;do
 COPYFILE_DISABLE=1 tar cf - interim.py | mier-connect ssh "$host" -- 'set -eu;cd /dev/shm/r1138;tar xf -;export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1;python3 interim.py >&2;python3 interim.py final >&2;tar cf - *-interim.npz'|tar xf -
done
