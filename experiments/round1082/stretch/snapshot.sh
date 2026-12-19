#!/bin/sh
set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
shasum -a 256 -c freeze.sha256
"$py" snapshot.py > progress.next
mv progress.next progress.log
cat progress.log
sh replay.sh
