#!/bin/bash
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
shasum -a 256 -c freeze.sha256
if [[ ${1:-} == all ]];then
 "$P" -B solve.py
 shasum -a 256 -c freeze.sha256
 bash forward.sh
 bash shell.sh
 bash controls.sh
 "$P" -B empty.py .0625
 "$P" -B empty.py .04
fi
"$P" -B profile999.py
"$P" -B verify.py full
"$P" -B condition.py
