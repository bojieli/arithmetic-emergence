set -eu
export OPENBLAS_NUM_THREADS=1
for w in 0.394591845 0.4089 0.412; do cp ../r466/d_fine_${w}_4_1_0.05_200_15000.bin .; done
g++ -O3 -march=native -ffast-math run.cpp -o run
python3 run.py
