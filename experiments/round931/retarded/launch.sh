set -eu
c++ -O3 -march=native -std=c++17 emit.cpp -o emit
for q in weak mixed pure;do ../../round408/clocks/.venv/bin/python emit.py 1 .125 $q & done
wait
