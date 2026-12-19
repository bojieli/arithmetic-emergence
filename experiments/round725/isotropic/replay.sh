set -eu
py=../../round408/clocks/.venv/bin/python
clang++ -dynamiclib -std=c++17 -O3 -march=native -ffast-math solver.cpp -o solver.dylib
"$py" run.py >data.txt
"$py" extra.py >>data.txt
"$py" score.py >summary.txt
"$py" bounds.py >bounds.txt
