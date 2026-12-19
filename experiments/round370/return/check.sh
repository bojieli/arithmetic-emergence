#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /tmp/check370.XXXXXXXX')
COPYFILE_DISABLE=1 tar cf - evaluate.py *_*.txt |ssh cloudml "cd '$d' && tar xf - 2>/dev/null && OPENBLAS_NUM_THREADS=1 python3 evaluate.py" >results.txt
cat results.txt
ssh cloudml "cd '$d' && cat >late.py && OPENBLAS_NUM_THREADS=1 python3 late.py" <late.py >late.txt
cat late.txt
ssh cloudml "cd '$d' && cat >figure.py && OPENBLAS_NUM_THREADS=1 python3 figure.py && cat boundary.svg" <figure.py |sed -n '/^<svg/,$p' >boundary.svg
