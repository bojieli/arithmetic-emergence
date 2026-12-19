set -eu
shasum -a 256 -c freeze.sha256
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
PY=${PY:-../../round408/clocks/.venv/bin/python}
uv run --offline --python 3.13 --with python-flint==0.9.0 python proof.py >proof.log
"$PY" estimate.py > estimate.log
"$PY" choose.py > choose.log
