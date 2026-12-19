set -eu
python3 late.py
g++ -O3 -march=native late.cpp -o late
for f in late*.bin;do ./late .5 .05 1 $f >$f.dat & done
wait
wc -l late*.dat
