set -eu
c++ -O3 -std=c++17 -march=native scatter.cpp -o scatter
for h in 2 1 .5;do
 for a in -10 24 48 80;do MASK=$a ../../../round408/clocks/.venv/bin/python run.py $h .125 200 mixed & done
 wait
done
