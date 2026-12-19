set -eu
python3 build.py
clang++ -O3 -ffast-math -std=c++17 charge.cpp -o charge
python3 run.py >run.log
