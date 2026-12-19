#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /tmp/compact371.XXXXXXXX')
COPYFILE_DISABLE=1 tar czf - run.py score.py *.dat *.json |ssh cloudml "cd '$d' && tar xzf - 2>/dev/null && OPENBLAS_NUM_THREADS=1 python3 score.py" >scores.txt
cat scores.txt
