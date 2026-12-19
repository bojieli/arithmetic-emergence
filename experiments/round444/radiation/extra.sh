set -eu
g++ -O3 -ffast-math -march=native probe.cpp -o probe
python3 extra.py
