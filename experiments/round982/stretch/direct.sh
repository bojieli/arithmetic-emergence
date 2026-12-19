#!/bin/bash
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
"$P" -B direct.py build
for tag in weak mixed pure; do "$P" -B direct.py "$tag" 1 .04 2184 3 0 & done
wait
