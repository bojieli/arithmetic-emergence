#!/bin/bash
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
if [[ ${1:-} == all ]];then
 bash run.sh
 bash adj.sh
 bash forward.sh
 "$P" -B store.py
 bash tail.sh
 bash delay.sh
 "$P" -B lag.py
 "$P" -B collapse.py
 "$P" -B transient.py
 "$P" -B isolate.py
 "$P" -B score1002.py full
else
 cat nonlinear.txt isolation.txt transient.txt
fi
"$P" -B sensitivity.py
"$P" -B lagcheck.py
"$P" -B span.py
"$P" -B figure.py
"$P" -B compare.py
"$P" -B postfig.py
