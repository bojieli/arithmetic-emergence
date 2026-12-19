#!/bin/sh
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
shasum -a 256 -c freeze.sha256
"$P" -B freeze.py measure lmp
"$P" -B freeze.py grid lmp
"$P" -B late.py
"$P" -B controls.py
"$P" -B neutral.py
