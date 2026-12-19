#!/bin/bash
set -eu
cd "$(dirname "$0")"
if [[ ${1:-summary} == full ]]; then bash evolve.sh; fi
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
"$py" check.py >check.txt
"$py" summary.py >moments.txt
"$py" soft.py >soft.txt
