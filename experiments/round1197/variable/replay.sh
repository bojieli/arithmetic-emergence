set -eu
cd "$(dirname "$0")"
shasum -a 256 -c freeze.sha256
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
"$py" test.py > check.log
cat check.log
