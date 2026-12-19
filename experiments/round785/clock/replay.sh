#!/bin/sh
set -eu
cd "$(dirname "$0")"
PY=${PYTHON:-../../round417/relational/.venv/bin/python}
"$PY" predict.py >forecasts.txt
"$PY" score.py >results.txt
"$PY" consistency.py >checks.txt
cat results.txt
