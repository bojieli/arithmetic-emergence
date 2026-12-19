set -eu
export OPENBLAS_NUM_THREADS=1
python3 build.py
g++ -O3 -march=native inst.cpp -o inst
python3 seed.py
for f in seed*.bin;do ./inst .5 .05 1 $f >$f.dat & done
wait
wc -l seed*.dat
