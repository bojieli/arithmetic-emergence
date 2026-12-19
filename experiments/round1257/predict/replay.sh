set -eu
PY=${PY:-../../round408/clocks/.venv/bin/python}
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
shasum -a 256 -c freeze.sha256
if [ "${1:-}" = full ]; then
 clang++ -std=c++17 -O3 -mcpu=native cut.cpp -o cut
 "$PY" generate.py > run.log
fi
"$PY" scores.py > scores.log
"$PY" check.py
"$PY" window.py > window.log
