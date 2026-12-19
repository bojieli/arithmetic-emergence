set -eu
cd "$(dirname "$0")"
shasum -a 256 -c freeze.sha256
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for trial in nonlinear second hessian positive
do
    "$py" "$trial.py" > "$trial.log"
    cat "$trial.log"
done
