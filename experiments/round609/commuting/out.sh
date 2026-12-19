set -eu
python3 outgoing.py
scp -O out.cpp cloudml3:/public-tools/r609/
mier-connect ssh cloudml3 -- 'cd /public-tools/r609; g++ -march=native -O3 -ffast-math out.cpp -o out; while [ $(ps -C ultra -o args=|grep -c "^./ultra ") -gt 2 ];do sleep 10;done
./out 1 .1 1 400 900000 >o1a.txt &
./out 1 .05 1 200 900000 >o1b.txt &
./out 1 .1 1 200 900000 >o1c.txt &
./out 1 .1 1 200 900000 phase >o1p.txt &
./out 2 .1 1 200 900000 phase >o2p.txt &
./out 1 .1 .5 200 900000 >o1d.txt &
wait'
ssh cloudml3 'cd /public-tools/r609; tar -czf - o??.txt'|tar -xzf -
