set -eu
py=../../round408/clocks/.venv/bin/python
"$py" algebra.py
clang++ -std=c++17 -O3 -ffast-math -march=native exact.cpp -o exact
./exact 4 .25 31000 sel.bin >alg4.dat &
./exact 2 .25 31000 sel.bin >alg2.dat &
./exact 4 .125 31000 sel.bin >algt.dat &
wait
"$py" exact.py >exact.txt
