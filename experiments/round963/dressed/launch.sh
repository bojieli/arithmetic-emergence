set -eu
python3 build.py
c++ -O3 -std=c++17 -march=native wave.cpp -o wave
for pair in mm pm mp pp;do PAIR=$pair ../../round408/clocks/.venv/bin/python wave.py 1 .125 240 300 & done
wait
