#!/bin/sh
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
shasum -a 256 -c protocol.sha256
"$P" -B one.py > results.txt
"$P" -B calibration.py > controls.txt
"$P" -B ambiguity.py > ambiguity.txt
