#!/bin/sh
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
"$P" -B kernel.py lmp
"$P" -B bands.py
"$P" -B sweep.py
