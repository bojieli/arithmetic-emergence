set -eu
python3 shifted.py >shifted.txt
tar -cf - Cs.bin swaprun.cpp swaptan.cpp *_swap.bin |ssh cloudml3 'cd /public-tools/r609; tar -xf -'
mier-connect ssh cloudml3 -- 'cd /public-tools/r609; g++ -O3 -march=native -ffast-math swaprun.cpp -o swaprun; g++ -O3 -march=native -ffast-math swaptan.cpp -o swaptan; while [ $(ps -C seeded,late -o args=|grep -c "^./") -gt 0 ];do sleep 10;done
./swaprun 1 .1 1 200 1500000 .001 >swap1.txt &
./swaprun 1 .1 1 200 1500000 0 >swap0.txt &
wait
for q in 0 1 2;do ./swaptan mixed_swap.bin $q 1 1 .1 75000 >swaptan$q.txt;done'
ssh cloudml3 'cd /public-tools/r609; tar -czf - swap?.txt swaptan?.txt'|tar -xzf -
