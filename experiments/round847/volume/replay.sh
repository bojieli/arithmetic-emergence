#!/bin/sh
set -eu
cd "$(dirname "$0")"
PY=${PYTHON:-../../round417/relational/.venv/bin/python}
"$PY" tests.py >tests.txt
"$PY" test_gradient.py >gradient_check.txt
"$PY" test_pipeline.py >pipeline.txt
"$PY" score.py >results.txt
if test -f results.csv; then
 "$PY" gradient.py >gradients.txt
 "$PY" interpolation.py >interpolation.txt
fi
if test -f balanced_.48_.02_0_240.npy && test -f results.csv; then
 "$PY" quality.py
 "$PY" sensitivity.py >sensitivity.txt
fi
