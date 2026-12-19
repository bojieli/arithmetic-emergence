#!/bin/sh
set -eu
cd "$(dirname "$0")"
PY=${PYTHON:-../../round417/relational/.venv/bin/python}
"$PY" assess.py
"$PY" summary.py >summary.txt
"$PY" intrinsic.py >intrinsic.txt
"$PY" resample.py >matched.txt
