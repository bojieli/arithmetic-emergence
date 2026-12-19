set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for b in 1.0 1.2; do cp /public-tools/r410/sol$b.npz .; done
python3 init.py
g++ -O3 -ffast-math -march=native radial.cpp -o radial
python3 run.py
