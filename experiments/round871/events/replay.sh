#!/bin/sh
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
shasum -a 256 -c protocol.sha256 confirm.sha256
"$P" test_events.py > tests.txt
"$P" crossing.py
"$P" summary.py > summary.txt
"$P" passage.py > passage.txt
"$P" lag.py > lag.txt
"$P" confirm.py > confirm.txt
