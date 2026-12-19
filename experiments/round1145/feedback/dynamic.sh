set -eu
clang++ -O3 -ffast-math -std=c++17 dynamic.cpp -o dynamic
python3 dynamic.py >dynamic.log
