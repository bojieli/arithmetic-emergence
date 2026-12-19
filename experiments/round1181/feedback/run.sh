set -eu
clang++ -O3 -std=c++17 fast.cpp -o fast
python3 run.py >results.log
