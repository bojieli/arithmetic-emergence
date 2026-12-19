#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
COPYFILE_DISABLE=1 tar cf - reduce.py |mier-connect ssh cloudml2 -- 'set -e;cd /public-tools/r1092;tar xf -;export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1;python3 reduce.py;tar cf - compact pids gpu*.log extra.pids extra*.log' |tar xf -
