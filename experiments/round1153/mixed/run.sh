set -eu
python3 make.py
clang++ -O3 -ffast-math -std=c++17 mixed.cpp -o mixed
python3 run.py
