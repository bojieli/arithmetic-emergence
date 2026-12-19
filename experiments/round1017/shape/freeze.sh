#!/bin/bash
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
"$P" -B run.py > projection.txt
"$P" -B fit.py > training.txt
"$P" -B hold.py > holdout.txt
"$P" -B audit.py > audit.txt
