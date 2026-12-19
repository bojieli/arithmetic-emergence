#!/bin/sh
set -eu
cd "$(dirname "$0")"
PY=${PYTHON:-../../round417/relational/.venv/bin/python}
"$PY" tests.py >tests.txt
"$PY" chirps.py >chirps.txt
"$PY" injection.py >injection.txt
"$PY" score.py >results.txt
"$PY" differences.py >differences.txt
if test -f matched.csv && test "$(wc -l <matched.csv)" -eq 37; then "$PY" windows.py >windows.txt; fi
