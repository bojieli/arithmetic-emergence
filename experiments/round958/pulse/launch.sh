set -eu
c++ -O3 -std=c++17 -march=native pulse.cpp -o pulse
../../round408/clocks/.venv/bin/python run.py
