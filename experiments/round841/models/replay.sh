#!/bin/sh
set -eu
cd "$(dirname "$0")"
PY=${PYTHON:-../../round417/relational/.venv/bin/python}
"$PY" compare.py >results.txt
"$PY" curvature.py >curvature.txt
"$PY" holdout.py >holdout.txt
