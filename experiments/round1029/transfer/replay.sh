#!/bin/sh
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
shasum -a 256 -c freeze.sha256
"$P" -B train1029.py >design.txt
shasum -a 256 -c freeze.sha256
"$P" -B test.py >scores.txt
"$P" -B ablate.py >ablate.txt
"$P" -B simple.py >simple.txt
