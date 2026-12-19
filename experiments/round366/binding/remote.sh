#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /tmp/binding366.XXXXXXXX')
echo "$d"
COPYFILE_DISABLE=1 tar cf - *.py protocol.md |ssh cloudml "cd '$d' && tar xf -"
ssh cloudml "cd '$d' && OPENBLAS_NUM_THREADS=1 python3 solve.py" >scores.txt
ssh cloudml "cd '$d' && sed '/^cases=/,\$d' solve.py >radial.py && OPENBLAS_NUM_THREADS=1 python3 follow.py" >follow.txt
