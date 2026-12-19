set -eu
shasum -a 256 -c freeze.sha256
PY=${PYTHON:-../../round417/relational/.venv/bin/python}
for src in gauge sampling irregular; do "$PY" "$src.py"; done
