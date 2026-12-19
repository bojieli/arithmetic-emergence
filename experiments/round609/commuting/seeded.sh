set -eu
python3 seeded.py
scp -O seeded.cpp cloudml3:/public-tools/r609/
mier-connect ssh cloudml3 -- 'cd /public-tools/r609; g++ -march=native -O3 -ffast-math seeded.cpp -o seeded; while [ $(ps -C late -o args=|grep -c "^./late ") -gt 2 ];do sleep 10;done
for dt in .05 .1;do for e in .001 .00025 -.001; do ./seeded 2 $dt 1 200 625000 $e >seed${dt}_${e}.txt & done;done;wait'
ssh cloudml3 'cd /public-tools/r609; tar -czf - seed*.txt'|tar -xzf -
