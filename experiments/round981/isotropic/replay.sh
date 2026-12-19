#!/bin/sh
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
"$P" -B measured981.py
"$P" -B -c 'import measured981; measured981.main("0.5_0.02")'
"$P" -B interpolation.py
