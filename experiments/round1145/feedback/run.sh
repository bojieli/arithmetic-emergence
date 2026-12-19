set -eu
clang++ -O3 -ffast-math -std=c++17 wave.cpp -o wave
python3 run.py >run.log
