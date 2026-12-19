#!/bin/bash
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
for tag in weak mixed pure;do "$P" -B run.py "$tag" .5 .02 1080 0 1 -1 & done
wait
"$P" -B run.py empty .5 .02 1080 1
