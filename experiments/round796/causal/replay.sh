#!/bin/sh
set -eu
cd "$(dirname "$0")"
PY=${PYTHON:-../../round417/relational/.venv/bin/python}
"$PY" run.py >results.txt
"$PY" diagnostics.py >diagnostics.txt
