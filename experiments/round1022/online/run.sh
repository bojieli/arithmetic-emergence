#!/bin/bash
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
for q in l m p empty;do "$P" -B simulate.py "$q" & ids+=("$!");done
for i in "${ids[@]}";do wait "$i";done
