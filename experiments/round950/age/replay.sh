#!/bin/sh
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
shasum -a 256 -c prospective.sha256
"$P" -B ages.py > results.txt
"$P" -B audit.py > audit.txt
sh future.sh --test > synthetic.txt
