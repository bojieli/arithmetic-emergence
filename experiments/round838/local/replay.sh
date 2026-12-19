#!/bin/sh
set -eu
cd "$(dirname "$0")"
PY=${PYTHON:-../../round417/relational/.venv/bin/python}
"$PY" kicked.py
"$PY" summary.py >results.txt
"$PY" boundary.py >boundary.txt
