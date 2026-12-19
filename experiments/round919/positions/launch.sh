set -eu
export AMP=1
c++ -O3 -march=native -std=c++17 scatter.cpp -o scatter
for h in 2 1;do
 for d in 200 240 300;do ../../round408/clocks/.venv/bin/python run.py $h .125 $d mixed & done
 wait
done
