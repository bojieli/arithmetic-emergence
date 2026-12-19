#!/bin/sh
set -eu
cd "$(dirname "$0")"
py=../../round408/clocks/.venv/bin/python
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
shasum -c freeze.sha256
"$py" measure.py | diff results.txt -
"$py" general.py | diff general.txt -
