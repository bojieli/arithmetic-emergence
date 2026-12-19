#!/bin/sh
set -eu
cd "$(dirname "$0")"
PY=${PYTHON:-../../round417/relational/.venv/bin/python}
"$PY" score.py
"$PY" summary.py >results.txt
"$PY" extension.py >ext.txt
"$PY" calibration.py >calibration.txt
"$PY" trigger.py >trigger.txt
