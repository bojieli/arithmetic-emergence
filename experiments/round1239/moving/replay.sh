set -eu
shasum -a 256 -c freeze.sha256
uv run --offline --python 3.13 --with python-flint==0.9.0 python proof.py > proof.log
PY=${PY:-../../round408/clocks/.venv/bin/python}
"$PY" validate.py > validate.log
