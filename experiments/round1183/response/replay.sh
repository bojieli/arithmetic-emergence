set -eu
cd "$(dirname "$0")"
shasum -a 256 -c freeze.sha256
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
for name in static edge
do
    "$py" "$name.py" > "$name.log"
    cat "$name.log"
done
