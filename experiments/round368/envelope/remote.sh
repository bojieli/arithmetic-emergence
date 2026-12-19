#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
cp ../../round366/binding/solve.py .
d=$(ssh cloudml 'mktemp -d /tmp/ground368.XXXXXXXX')
echo "$d"
COPYFILE_DISABLE=1 tar cf - *.py protocol.md wave.cpp go.sh extra.sh expand.md long.sh |ssh cloudml "cd '$d' && tar xf - 2>/dev/null"
ssh cloudml "cd '$d' && OPENBLAS_NUM_THREADS=1 python3 profile.py" >profile.txt
ssh cloudml "cd '$d' && bash go.sh && cat data.txt" >data.txt
ssh cloudml "cd '$d' && bash extra.sh && OPENBLAS_NUM_THREADS=1 python3 score.py" >summary.txt
ssh cloudml "cat '$d/expanded.txt'" >expanded.txt
ssh cloudml "cd '$d' && bash long.sh && cat long.txt" >long.txt
ssh cloudml "cd '$d' && OPENBLAS_NUM_THREADS=1 python3 figure.py" >longcheck.txt
ssh cloudml "cat '$d/retention.svg'" >retention.svg
