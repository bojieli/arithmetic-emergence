set -eu
sed 's/1400/9600/;s/100\*K/8000*K/' dress.cpp >long.cpp
clang++ -O3 -ffast-math -std=c++17 long.cpp -o long
../../round408/clocks/.venv/bin/python long.py >long.log
