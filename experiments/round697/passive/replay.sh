set -eu
py=../../round408/clocks/.venv/bin/python
clang++ -std=c++17 -march=native -O3 -ffast-math test.cpp -o test
"$py" run.py >pilot.log
"$py" refine.py
"$py" score.py >results.txt
