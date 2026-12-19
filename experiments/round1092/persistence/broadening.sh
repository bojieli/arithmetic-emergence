#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
COPYFILE_DISABLE=1 tar cf - broadening.py |mier-connect ssh cloudml2 -- 'set -e;cd /public-tools/r1092;tar xf -;export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1;python3 broadening.py >curvature.log;tar cf - curvature curvature.log' |tar xf -
