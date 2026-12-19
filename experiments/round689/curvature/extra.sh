set -eu
PY=${PYTHON:-../../round417/relational/.venv/bin/python}
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1
shasum -a 256 -c regular.sha256
"$PY" extra.py > extra.txt
