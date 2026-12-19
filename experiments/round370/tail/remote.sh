#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /tmp/tail370.XXXXXXXX')
COPYFILE_DISABLE=1 tar cf - verify.py protocol.md inputs |ssh cloudml "cd '$d' && tar xf - 2>/dev/null && cd inputs && OPENBLAS_NUM_THREADS=1 python3 ../verify.py >scores.txt"
ssh cloudml "cd '$d/inputs' && tar cf - scores.txt all.txt" |tar xf -
