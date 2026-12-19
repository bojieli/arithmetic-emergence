set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
py=../../round408/clocks/.venv/bin/python
clang++ -std=c++17 -O3 -framework Accelerate micro.cpp -o micro
printf '24\n36\n48\n60\n72\n84\n'|xargs -P 3 -n1 "$py" micro.py
"$py" micro.py > micro.txt
