set -eu
py=${PYTHON:-../../round408/clocks/.venv/bin/python3}
"$py" transport.py
src=../../round819/relax/init.bin
for f in strict closed;do clang++ -std=c++17 -O3 -ffast-math -mcpu=native ../../round828/store/"$f.cpp" -o "$f";done
for f in transport route; do clang++ -std=c++17 -O3 -ffast-math -mcpu=native "$f.cpp" -o "$f";done
./route 16 16 6 .9 <"$src" >route.txt
./transport 16 16 6 .9 1 <"$src" >transport16.txt
./transport 16 1 6 .9 1 <"$src" >transport1.txt
./strict 16 1 6 .9 1 <"$src" >strict1.txt
./strict 16 16 6 1 <"$src" >strict16.txt
./closed 16 1 6 .9 1 <"$src" >pool1.txt
