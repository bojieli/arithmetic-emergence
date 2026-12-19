set -eu
scp -O ultra.cpp cloudml3:/public-tools/r609/
mier-connect ssh cloudml3 -- 'cd /public-tools/r609; g++ -march=native -O3 -ffast-math ultra.cpp -o ultra; while [ $(ps -C extra -o args=|grep -c "^./extra ") -gt 2 ];do sleep 10;done; for q in 1 2;do
 ./ultra $q .2 1 200 1500000 >u${q}a.txt &
 ./ultra $q .1 1 200 1500000 >u${q}b.txt &
 ./ultra $q .2 1.25 300 1500000 >u${q}c.txt &
done;wait'
ssh cloudml3 'cd /public-tools/r609; tar -czf - u??.txt'|tar -xzf -
