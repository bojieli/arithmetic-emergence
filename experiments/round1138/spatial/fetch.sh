#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
for host in cloudml2 cloudml;do
 if test "$host" = cloudml;then dir=/dev/shm/r1138; else dir=/dev/shm/r1138;fi
 COPYFILE_DISABLE=1 tar cf - reduce.py centroid.py aperture.py|mier-connect ssh "$host" -- "set -eu;cd $dir; export TMPDIR=$dir OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1;tar xf -; python3 reduce.py plan >&2;python3 centroid.py plan >&2;python3 aperture.py plan >&2;cp pids $host.pids; tar cf - compact *.log $host.pids"|tar xf -
done
