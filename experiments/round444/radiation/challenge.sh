set -eu
export OPENBLAS_NUM_THREADS=1
python3 extended.py
g++ -O3 -ffast-math -march=native extended.cpp -o extended
g++ -O3 -ffast-math -march=native distant.cpp -o distant
python3 challenge.py
