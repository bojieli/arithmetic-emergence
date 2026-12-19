set -eu
cp ../r501/*.bin .
python3 build.py
g++ -O3 -march=native -ffast-math clock.cpp -o clock
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
python3 panel.py base
python3 panel.py pair
python3 panel.py fine
