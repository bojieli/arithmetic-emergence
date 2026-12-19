set -eu
c++ -O3 -std=c++17 -march=native emit.cpp -o emit
for q in weak mixed pure;do
 for p in '2 .125' '1 .125' '1 .0625';do
 ../../round408/clocks/.venv/bin/python emit.py $p $q &
 done
 wait
done
