#!/bin/sh
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
for f in summary measure perturb matched decompose dense directcheck;do "$P" -B "$f.py";done
