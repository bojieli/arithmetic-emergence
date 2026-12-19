set -eu
c++ -O3 -march=native -std=c++17 scatter.cpp -o scatter
for h in 2 1;do
 for a in 1 .75 .5;do AMP=$a ../../round408/clocks/.venv/bin/python run.py $h .125 200 mixed & done
 wait
done
