#!/bin/bash
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
"$P" -B lag.py > lag.txt
"$P" -B lagcheck.py > lagcheck.txt
"$P" -B collapse.py > collapse.txt
"$P" -B postfig.py
cat lag.txt lagcheck.txt collapse.txt
bash replay.sh > /dev/null
