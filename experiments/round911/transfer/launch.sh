set -eu
c++ -std=c++17 -O3 -march=native scatter.cpp -o scatter
for d in 200 240 300;do ../../round408/clocks/.venv/bin/python run.py 2 .125 $d mixed & done
../../round408/clocks/.venv/bin/python run.py 2 .125 200 pure &
wait
for d in 200 240 300;do ../../round408/clocks/.venv/bin/python run.py 1 .125 $d mixed & done
../../round408/clocks/.venv/bin/python run.py 2 .0625 200 mixed &
wait
