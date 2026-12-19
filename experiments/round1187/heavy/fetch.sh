#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
COPYFILE_DISABLE=1 tar cf - audit.py reduce.py centroid.py aperture.py | mier-connect ssh cloudml2 -- 'set -eu;cd /dev/shm/r1187;tar xf -;export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1;python3 -u reduce.py plan >&2;python3 centroid.py plan >&2;python3 aperture.py plan >&2;python3 audit.py plan >plan.audit;tar cf - plan.audit compact *.log pids' | tar xf -
