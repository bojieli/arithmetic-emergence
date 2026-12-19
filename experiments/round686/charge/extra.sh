set -eu
py=../../round408/clocks/.venv/bin/python
"$py" improved.py
clang++ -std=c++17 -ffast-math -O3 -march=native modified.cpp -o modified
for h in 4 3.2 2.5 2; do ./modified $h .25 40000 sel.bin > w${h}a.dat & done
./modified 4 .25 40000 rnd.bin > random.dat &
./modified 4 .125 40000 sel.bin > w4b.dat &
wait
for h in 2 2.5; do ./modified $h .125 40000 sel.bin > w${h}b.dat & done
./modified 4 .0625 40000 sel.bin > w4c.dat &
wait
