#!/bin/sh
set -eu
cd "$(dirname "$0")"
PY=${PYTHON:-../../round417/relational/.venv/bin/python}
"$PY" events.py >controls.txt
"$PY" summary.py >results.txt
"$PY" envelope.py >bounds.txt
"$PY" offset.py >offset.txt
