set -eu
py=../../round408/clocks/.venv/bin/python
for f in scatter wave;do c++ -std=c++17 -O3 -march=native $f.cpp -o $f;done
for h in 2 1;do
 for a in 1 .75 .5;do
  AMP=$a $py wave.py $h .125 200 >wave$a-$h.log &
  AMP=$a $py scatter.py $h .125 200 mixed >scatter$a-$h.log &
 done
 wait
done
