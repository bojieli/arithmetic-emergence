set -eu
export AMP=1
c++ -O3 -std=c++17 -march=native wave.cpp -o wave
for i in 1 2 3 4;do SHIFT=$i ../../round408/clocks/.venv/bin/python wave.py 1 .125 240 >wave$i.log & done
wait
