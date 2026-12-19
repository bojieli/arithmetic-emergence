#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
COPYFILE_DISABLE=1 tar cf - reduce.py centroid.py audit.py launch_check.py | mier-connect ssh cloudml3 -- 'set -eu;cd /dev/shm/r1155;tar xf -;export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1;python3 -u reduce.py plan >&2;python3 centroid.py plan >&2;python3 audit.py >audit.log;python3 launch_check.py >launch_check.log;sha256sum *.bin >raw.sha256;tar cf - compact *.log pids raw.sha256' | tar xf -
