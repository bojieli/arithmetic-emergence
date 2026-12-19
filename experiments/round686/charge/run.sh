set -eu
py=../../round408/clocks/.venv/bin/python
"$py" init.py
"$py" gen.py
clang++ -std=c++17 -ffast-math -O3 -march=native radial.cpp -o radial
for h in 4 3.2 2.5 2; do ./radial $h .25 40000 sel.bin > sel_${h}_.25.txt & done
./radial 4 .25 40000 rnd.bin > rnd_4_.25.txt &
./radial 4 .125 40000 sel.bin > sel_4_.125.txt &
wait
for h in 2 2.5; do ./radial $h .125 40000 sel.bin > sel_${h}_.125.txt & done
./radial 4 .0625 40000 sel.bin > sel_4_.0625.txt &
wait
