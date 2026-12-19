#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c freeze.sha256
shasum -a 256 -c analysis.sha256
"${PYTHON:-../../round417/relational/.venv/bin/python}" -B score.py > score.txt
