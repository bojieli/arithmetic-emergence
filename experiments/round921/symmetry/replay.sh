set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
clang++ -O3 -std=c++17 -dynamiclib ../../round725/isotropic/solver.cpp -o solver.dylib
clang++ -O3 -std=c++17 -dynamiclib all.cpp -o all.dylib
for p in proof layer shift all patch score defect seam
do
 ../../round408/clocks/.venv/bin/python "$p.py" > "$p.txt"
done
