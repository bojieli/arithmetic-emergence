set -eu
g++ -O3 -ffast-math -march=native large.cpp -o large
python3 large.py
