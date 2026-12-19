#!/bin/bash
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
shasum -a 256 -c freeze.sha256
"$P" -B run.py
"$P" -B fit.py
"$P" -B hold.py
"$P" -B audit.py
