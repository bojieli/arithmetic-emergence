set -eu
py=../../round408/clocks/.venv/bin/python
for f in wave scatter;do c++ -O3 -std=c++17 -march=native $f.cpp -o $f;done
for h in 1 2;do
 for pair in mp pp pw pm;do PAIR=$pair $py wave.py $h .125 240 300 >$pair$h.log & done
 for d in 240 300;do
  for pair in mp pp pw pm;do $py run.py $h .125 $d $pair & done
  wait
 done
done
