set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
py=../../round408/clocks/.venv/bin/python
clang++ -O3 -std=c++17 -shared -fPIC ../../round889/plane/solver.cpp -o solver.dylib
$py run974.py >run.txt
$py witness.py >witness.txt
