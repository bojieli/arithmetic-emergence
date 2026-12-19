#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /tmp/exterior.XXXXXXXX')
echo "$d"
COPYFILE_DISABLE=1 tar cf - protocol.md build.py kernel.cpp run.sh score.py follow.sh validate.py | ssh cloudml "cd '$d' && tar xf -"
ssh cloudml "set -e; cd '$d'; sha256sum run.sh build.py kernel.cpp protocol.md >inputs.sha256; bash run.sh >log 2>&1; OPENBLAS_NUM_THREADS=1 python3 score.py >scores.txt; bash follow.sh"
ssh cloudml "cd '$d' && tar cf - scores.txt late.txt validation.txt inputs.sha256 log" | tar xf -
