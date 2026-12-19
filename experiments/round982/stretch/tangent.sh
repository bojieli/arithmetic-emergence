#!/bin/bash
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
"$P" -B tangent.py build
for s in 2 3;do
 for tag in weak mixed pure;do "$P" -B tangent.py "$tag" 1 .0625 "$((528+552*s))" 1 "$s" & done
 wait
done
