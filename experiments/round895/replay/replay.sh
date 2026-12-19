#!/bin/sh
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
shasum -a 256 -c protocol.sha256
"$P" -B score895.py > summary.txt
"$P" -B rerun.py > rerun.txt
