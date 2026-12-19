set -eu
c++ -std=c++17 -O3 -march=native long.cpp -o long
for tag in weak mixed pure;do ../../round408/clocks/.venv/bin/python long.py $tag 1 .125 1100 >$tag.log & done
wait
../../round408/clocks/.venv/bin/python predict.py
