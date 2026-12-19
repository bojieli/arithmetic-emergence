#!/bin/bash
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
"$P" -B agebuild.py
for q in l p;do for hold in loaded stripped;do "$P" -B agefrac.py "$q" "$hold" & ids+=("$!");done;done
for i in "${ids[@]}";do wait "$i";done
ids=()
for q in l m p;do "$P" -B agechirp.py "$q" & ids+=("$!");done
for i in "${ids[@]}";do wait "$i";done
