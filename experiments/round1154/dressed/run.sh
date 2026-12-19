set -eu
python3 make.py
clang++ -O3 -ffast-math -std=c++17 dress.cpp -o dress
../../round408/clocks/.venv/bin/python run.py >results.log
