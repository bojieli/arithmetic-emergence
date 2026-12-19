#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /tmp/trace362.XXXXXXXX')
COPYFILE_DISABLE=1 tar cf - protocol.md trace.py |ssh cloudml "cd $d && tar xf -"
ssh cloudml "cd $d && sha256sum protocol.md trace.py > inputs.sha256 && OPENBLAS_NUM_THREADS=1 python3 trace.py > results.txt && tar cf - inputs.sha256 results.txt" | tar xf -
