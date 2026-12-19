#!/bin/sh
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
shasum -a 256 -c freeze.sha256
"$P" -B age.py "${1:-historical}"
