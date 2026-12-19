set -eu
python3 extend.py
clang++ -O3 -ffast-math -std=c++17 extend.cpp -o extend
../../round408/clocks/.venv/bin/python predict.py >predict.log
