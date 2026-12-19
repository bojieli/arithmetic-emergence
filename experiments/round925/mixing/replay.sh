set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
py=../../round408/clocks/.venv/bin/python
clang++ -O3 -std=c++17 -dynamiclib ../../round725/isotropic/solver.cpp -o solver.dylib
for p in grow markov curl control large markers pilot grid fastgrid
do
 "$py" "$p.py" > "$p.txt"
done
