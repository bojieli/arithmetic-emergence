#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
COPYFILE_DISABLE=1 tar cf - reduce.py centroid.py aperture.py sampling.py | mier-connect ssh cloudml2 -- 'set -eu;cd /dev/shm/r1140;export TMPDIR=/dev/shm/r1140;tar xf -;export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1;python3 -u reduce.py plan >&2;python3 centroid.py plan >&2;python3 aperture.py plan >&2;python3 sampling.py >&2;sha256sum compact/*.npz >returned.sha256;tar cf - compact *.log pids returned.sha256' | tar xf -
