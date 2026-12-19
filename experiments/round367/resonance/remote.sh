#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /tmp/res367.XXXXXXXX')
echo "$d"
cp ../../round365/cone/speed.py .
COPYFILE_DISABLE=1 tar cf - *.py protocol.md |ssh cloudml "cd '$d' && tar xf - 2>/dev/null"
ssh cloudml "cd '$d' && OPENBLAS_NUM_THREADS=1 python3 bound.py" >bounds.txt
ssh cloudml "cd '$d' && OPENBLAS_NUM_THREADS=1 python3 axis.py" >axis.txt
ssh cloudml "cd '$d' && OPENBLAS_NUM_THREADS=1 python3 direct.py" >direct.txt
ssh cloudml "cd '$d' && OPENBLAS_NUM_THREADS=1 python3 exact.py" >exact.txt
