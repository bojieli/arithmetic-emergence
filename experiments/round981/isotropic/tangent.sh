#!/bin/bash
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
for tag in weak mixed pure;do "$P" -B tangent.py "$tag" .5 .04 1080 1 & done
wait
