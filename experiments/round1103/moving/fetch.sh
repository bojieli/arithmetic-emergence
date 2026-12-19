#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
COPYFILE_DISABLE=1 tar cf - reduce.py centroid.py | mier-connect ssh cloudml2 -- 'set -eu;cd /tmp/r1103;tar xf -;export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1;python3 -u reduce.py plan extra follow more >&2;python3 centroid.py plan extra follow more >&2;tar cf - compact *.log pids extra.pids follow.pids more.pids' | tar xf -
