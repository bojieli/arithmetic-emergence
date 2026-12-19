#!/bin/sh
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
shasum -a 256 -c protocol.sha256
"$P" -B count.py > checks.txt
"$P" -B summary.py > summary.txt
"$P" -B trend.py > trend.txt
"$P" -B transfer.py > transfer.txt
