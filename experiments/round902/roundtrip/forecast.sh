set -eu
c++ -std=c++17 -march=native -O3 wave.cpp -o wave
../../round408/clocks/.venv/bin/python run.py 1 .125 200 240 300
