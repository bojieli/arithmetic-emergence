set -eu
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
py=../../round408/clocks/.venv/bin/python
clang++ -std=c++17 -shared -fPIC -O3 ../../round537/async/extend.cpp -o extend.so
"$py" -u orient.py >results.txt
"$py" check.py >checks.txt
"$py" summary.py >summary.txt
"$py" stress.py >stress.txt
"$py" adapt.py >adapt.txt
"$py" certificate.py >certificate.txt
