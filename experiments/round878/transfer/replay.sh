#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
"${PYTHON:-../../round417/relational/.venv/bin/python}" -B transfer.py > results.txt
"${PYTHON:-../../round417/relational/.venv/bin/python}" -B calibration.py
