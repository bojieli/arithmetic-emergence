#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
COPYFILE_DISABLE=1 tar cf - reduce.py centroid.py aperture.py | mier-connect ssh cloudml -- 'set -eu;cd /dev/shm/r1136;export TMPDIR=/dev/shm/r1136;tar xf -;export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1;python3 -u reduce.py plan >&2;python3 centroid.py plan >&2;python3 aperture.py plan >&2;tar cf - compact *.log pids' | tar xf -
