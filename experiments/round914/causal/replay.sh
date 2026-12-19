#!/bin/sh
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
shasum -a 256 -c protocol.sha256
"$P" -B compare914.py > dense.txt
for m in masks match validation;do
    "$P" -B "$m.py" > "$m.txt"
done
"${PYTHON:-../../round417/relational/.venv/bin/python}" -B orientation.py > orientation.txt
