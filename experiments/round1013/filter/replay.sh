#!/bin/bash
set -eu
cd "$(dirname "$0")"
P=${PYTHON:-../../round417/relational/.venv/bin/python}
"$P" -B design.py
"$P" -B score.py
"$P" -B checks.py
"$P" -B floor.py
