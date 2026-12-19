#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
COPYFILE_DISABLE=1 tar cf - delayed.py |mier-connect ssh cloudml2 -- 'set -e; mkdir -p /tmp/r1108; cd /tmp/r1108; tar xf -; OPENBLAS_NUM_THREADS=1 python3 delayed.py;tar cf - delayed'|tar xf -
