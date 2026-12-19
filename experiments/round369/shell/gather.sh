#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /tmp/score369.XXXXXXXX')
COPYFILE_DISABLE=1 tar cf - analyse.py prepare.py score.py *.txt *.json |ssh cloudml "cd '$d' && tar xf - 2>/dev/null && export OPENBLAS_NUM_THREADS=1 && python3 prepare.py && python3 analyse.py" >comparison.txt
