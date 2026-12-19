#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /tmp/vtest371.XXXXXXXX')
COPYFILE_DISABLE=1 tar czf - run.py score.py variational.py d*.json d*.dat |ssh cloudml "cd '$d' && tar xzf - 2>/dev/null && export OPENBLAS_NUM_THREADS=1 && python3 variational.py >variational.txt && python3 score.py >scores.txt"
ssh cloudml "cd '$d' && tar cf - scores.txt variational.txt" |tar xf -
COPYFILE_DISABLE=1 tar cf - figure.py momentum.py |ssh cloudml "cd '$d' && tar xf - 2>/dev/null && export OPENBLAS_NUM_THREADS=1 && python3 figure.py && python3 momentum.py >momentum.txt && tar cf - timing.svg momentum.txt" |tar xf -
