#!/bin/bash
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
if [[ ${1:-} == all ]];then bash run.sh;fi
"$P" -B train994.py
"$P" -B bounds.py
"$P" -B witness.py
"$P" -B exact.py
if [[ ${1:-} == all ]];then bash forward.sh; bash shell.sh;fi
"$P" -B check.py
"$P" -B evaluate.py
