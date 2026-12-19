set -eu
clang++ -std=c++17 -O3 solve.cpp -o solve
python3 -u run.py >measured.log
