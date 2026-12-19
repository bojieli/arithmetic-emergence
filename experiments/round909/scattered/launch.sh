set -eu
c++ -O3 -march=native -std=c++17 scatter.cpp -o scatter
for d in 200 240 300;do ../../round408/clocks/.venv/bin/python run.py $d 2 .125 mixed & done
../../round408/clocks/.venv/bin/python run.py 200 2 .125 pure &
wait
