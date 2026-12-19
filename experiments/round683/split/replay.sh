#!/bin/sh
set -eu
cd "$(dirname "$0")"
${CXX:-c++} -O3 -ffast-math -march=native -std=c++17 split.cpp -o split
run(){
 name=$1;shift
 ./split "$@" >"$name.part" && mv "$name.part" "$name.txt"
}
run standard 1 .0625 1500 800 0 0 &
run check 1 .0625 1500 800 1 0 &
run checkout 1 .0625 1500 800 1 .1 &
run outbig 1 .0625 1500 1200 1 .1 &
run checklocal 1 .0625 1500 800 2 0 &
run reflect 1 .0625 1500 800 3 0 &
wait
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
"$py" early.py > early.txt
run exact 1 .05 41000 800 1 0 &
run local 1 .05 41000 800 2 0 &
run sponge 1 .05 41000 800 0 0 &
run dt 1 .1 41000 800 2 0 &
run big 1 .1 41000 1200 2 0 &
run fixed 1 .1 41000 1200 2 0 400 &
wait
"$py" score.py > results.txt
"$py" flux.py > flux.txt
"$py" validate.py > validation.txt
${CXX:-c++} -O3 -ffast-math -march=native -std=c++17 extended.cpp -o extended
./extended 1 .05 5000 800 1 0 >buffer.txt
"$py" cross.py > cross.txt
"$py" offset.py > offset.txt
"$py" budget.py > budget.txt
