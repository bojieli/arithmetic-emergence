set -eu
cd "$(dirname "$0")"
shasum -a 256 -c freeze.sha256
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
"$py" certify.py > certified.log
"$py" check.py > check.log
"$py" optimize.py > initial.log
cat certified.log check.log
