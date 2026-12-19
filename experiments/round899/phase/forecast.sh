set -eu
c++ -O3 -march=native -std=c++17 wave.cpp -o wave
for j in 0 1 2 3 4;do SHIFT=$j ../../round408/clocks/.venv/bin/python run.py 1 .125 200 >shift$j.log & done
wait
../../round408/clocks/.venv/bin/python forecast.py
