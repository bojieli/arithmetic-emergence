set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
clang++ -O3 -std=c++17 -dynamiclib ../../round889/plane/solver.cpp -o solver.dylib
shasum -a 256 -c protocol.sha256
py=../../round408/clocks/.venv/bin/python
"$py" experiment.py
"$py" summary.py > summary.txt
shasum -a 256 -c typical.sha256
"$py" typical.py > typical.txt
"$py" bounds.py > bounds.txt
