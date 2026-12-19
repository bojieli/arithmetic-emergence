set -eu
export AMP=1
py=../../round408/clocks/.venv/bin/python
for f in wave scatter;do c++ -O3 -std=c++17 -march=native $f.cpp -o $f;done
for h in 2 1;do
 $py wave.py $h .125 240 300 >wave$h.log &
 for d in 240 300;do $py run.py $h .125 $d mixed & done
 wait
done
