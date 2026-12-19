set -eu
python3 make.py
clang++ -O3 -ffast-math -std=c++17 rescale.cpp -o rescale
python3 run.py >run.log
