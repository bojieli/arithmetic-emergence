#!/bin/sh
set -eu
cd "$(dirname "$0")"
PY=${PYTHON:-../../round417/relational/.venv/bin/python}
"$PY" validate.py
"$PY" summary.py > results.txt
"$PY" relabel.py > relabel.txt
