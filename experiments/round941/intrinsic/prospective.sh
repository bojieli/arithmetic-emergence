#!/bin/sh
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
shasum -a 256 -c future.sha256
"$P" -B future.py "$1"
