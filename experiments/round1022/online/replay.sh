#!/bin/bash
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
shasum -a 256 -c freeze.sha256
if [[ ${1:-} == all ]]; then
 "$P" -B model.py
 bash run.sh
 bash fractional.sh
 "$P" -B dense.py
 bash accurate.sh
 bash age.sh
 bash quad.sh
fi
"$P" -B score.py
"$P" -B extras.py
"$P" -B ages.py
"$P" -B ages_q.py
