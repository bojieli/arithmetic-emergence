set -eu
py=${PYTHON:-../../round408/clocks/.venv/bin/python3}
"$py" extended.py
clang++ -std=c++17 -O3 -ffast-math -mcpu=native extended.cpp -o extended
src=../../round819/relax/init.bin
./closed 16 64 6 .9 <"$src" >slow.txt
./extended 16 1024 6 .9 <"$src" >wait.txt
./closed 16 16 24 .5 .9 1 <"$src" >wide.txt
./extended 16 -16 6 .9 <"$src" >initial.txt
