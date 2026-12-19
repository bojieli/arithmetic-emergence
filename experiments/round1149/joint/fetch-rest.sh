#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
COPYFILE_DISABLE=1 tar cf - audit.py reduce.py centroid.py aperture.py | mier-connect ssh cloudml2 -- 'set -eu;cd /dev/shm/r1149;tar xf -;export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1;python3 -u reduce.py rest.plan >&2;python3 centroid.py rest.plan >&2;python3 aperture.py rest.plan >&2;python3 audit.py rest.plan >rest.plan.audit;tar cf - rest.plan.audit compact *.log rest.pids' | tar xf -
