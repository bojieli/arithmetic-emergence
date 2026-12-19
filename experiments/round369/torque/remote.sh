#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /tmp/torque369.XXXXXXXX');echo "$d"
COPYFILE_DISABLE=1 tar cf - protocol.md run.py |ssh cloudml "cd '$d' && tar xf - 2>/dev/null && OPENBLAS_NUM_THREADS=1 python3 run.py >results.txt"
ssh cloudml "cd '$d' && tar cf - *.txt" |tar xf -
cat results.txt
COPYFILE_DISABLE=1 tar cf - odd.py odd.md |ssh cloudml "cd '$d' && tar xf - 2>/dev/null && OPENBLAS_NUM_THREADS=1 python3 odd.py" >odd.txt
ssh cloudml "cd '$d' && cat >bounded.py && OPENBLAS_NUM_THREADS=1 python3 bounded.py" <bounded.py >bounded.txt
ssh cloudml "cd '$d' && cat >control.py && OPENBLAS_NUM_THREADS=1 python3 control.py" <control.py >control.txt
COPYFILE_DISABLE=1 tar cf - figure.py control.txt |ssh cloudml "cd '$d' && tar xf - 2>/dev/null && OPENBLAS_NUM_THREADS=1 python3 figure.py && cat torque.svg" >torque.svg
