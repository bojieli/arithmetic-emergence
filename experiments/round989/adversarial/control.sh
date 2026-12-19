#!/bin/bash
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
"$P" -B controlwave.py pure 1 .04 2184 2 .5 -.5 &
"$P" -B controlwave.py pure 1 .0625 2184 2 0 1 -1 &
"$P" -B controlwave.py empty 1 .04 2184 2 1 &
wait
