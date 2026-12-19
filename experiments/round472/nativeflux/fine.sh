set -eu
export OPENBLAS_NUM_THREADS=1
for w in 0.394591845 0.4089 0.412; do cp ../r466/native_${w}_4.npz .; done
python3 finer.py
