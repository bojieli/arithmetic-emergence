set -eu
g++ -O3 -ffast-math -march=native outer.cpp -o outer
python3 extend.py
python3 outer.py
