#!/bin/bash
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
"$P" -B quad.py
for q in l p;do for hold in loaded stripped;do "$P" -B agefrac_q.py "$q" "$hold" & ids+=("$!");done;done
for i in "${ids[@]}";do wait "$i";done
ids=()
for q in l m p;do "$P" -B agechirp_q.py "$q" & ids+=("$!");done
for i in "${ids[@]}";do wait "$i";done
