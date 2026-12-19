set -eu
py=${PYTHON:-../../round408/clocks/.venv/bin/python3}
"$py" lock.py
clang++ -std=c++17 -O3 -ffast-math -mcpu=native lock.cpp -o lock
src=../../round819/relax/init.bin
./lock 16 16 6 .9 <"$src" >lock.txt
cut -d' ' -f3- lock.txt >locktrim.txt
clang++ -std=c++17 -O3 -ffast-math -mcpu=native ../../round828/store/closed.cpp -o closed
./closed 16 26 6 .9 <"$src" >immediate.txt
