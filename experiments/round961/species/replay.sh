#!/bin/sh
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
"$P" -B transfer.py > results.txt
"$P" -B sensitivity.py > sensitivity.txt
