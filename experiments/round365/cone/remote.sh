#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /tmp/cone365.XXXXXXXX')
echo "$d"
cp ../../round363/speed/speed.py speed.py
COPYFILE_DISABLE=1 tar cf - *.py protocol.md | ssh cloudml "cd '$d' && tar xf -"
ssh cloudml "cd '$d' && OPENBLAS_NUM_THREADS=1 python3 cert.py" >cert.txt
ssh cloudml "cd '$d' && OPENBLAS_NUM_THREADS=1 python3 seven.py" >seven.txt
ssh cloudml "cd '$d' && OPENBLAS_NUM_THREADS=1 python3 measure.py" >measure.txt
