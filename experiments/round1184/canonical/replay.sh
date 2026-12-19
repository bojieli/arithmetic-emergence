#!/bin/sh
set -eu
cd "$(dirname "$0")"
"${PYTHON:-../../round408/clocks/.venv/bin/python}" -B verify.py > replay.log
cat replay.log
