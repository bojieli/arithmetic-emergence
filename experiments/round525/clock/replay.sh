set -eu
export OPENBLAS_NUM_THREADS=1
g++ -O3 -march=native -ffast-math clock.cpp -o clock
python3 run.py
python3 disorder.py
python3 high.py
python3 both.py
PYTHON=python3 sh local.sh
