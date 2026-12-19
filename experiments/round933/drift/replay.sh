#!/bin/sh
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
shasum -a 256 -c protocol.sha256
"$P" -B drift.py > scores.txt
"$P" -B stress.py > stress.txt
"$P" -B family.py > family.txt
