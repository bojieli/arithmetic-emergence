#!/bin/sh
set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
shasum -a 256 -c freeze.sha256
(cd ../../round1080/forecast && shasum -a 256 -c long.sha256)
"$py" validate.py > validation.log
cat validation.log
"$py" score.py > score.log
cat score.log
