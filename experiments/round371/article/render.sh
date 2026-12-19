#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /tmp/article371.XXXXXXXX')
COPYFILE_DISABLE=1 tar cf - -C ../article change.py render.py art -C ../../round370/article article.md |ssh cloudml "cd '$d' && tar xf - 2>/dev/null && python3 change.py && python3 render.py"
ssh cloudml "cd '$d' && tar cf - article.md article.html" |tar xf -
