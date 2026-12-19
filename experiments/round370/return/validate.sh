#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /tmp/validate370.XXXXXXXX')
COPYFILE_DISABLE=1 tar cf - validate.py *_*.txt |ssh cloudml "cd '$d' && tar xf - 2>/dev/null && OPENBLAS_NUM_THREADS=1 python3 validate.py" >validation.txt
cat validation.txt
