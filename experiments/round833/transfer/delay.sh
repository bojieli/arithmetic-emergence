set -eu
py=${PYTHON:-../../round408/clocks/.venv/bin/python3}
"$py" delay.py
for f in delay; do clang++ -std=c++17 -O3 -ffast-math -mcpu=native "$f.cpp" -o "$f";done
src=../../round819/relax/init.bin
./delay 16 16 6 .9 1 <"$src" >delayed.txt
cut -d' ' -f3- delayed.txt >delaytrim.txt
clang++ -std=c++17 -O3 -ffast-math -mcpu=native ../../round828/store/strict.cpp -o strict
./strict 16 26 6 .9 1 <"$src" >strict26.txt
