set -eu
python3 tangent.py >seed.txt
tar -cf - tangent.cpp base.bin finite.bin pert.bin |ssh cloudml3 'cd /public-tools/r594; tar -xf -'
mier-connect ssh cloudml3 -- 'cd /public-tools/r594; g++ -march=native -O3 -ffast-math tangent.cpp -o tangent
while [ $(ps -C test -o args=|grep -c "^./test ") -gt 4 ]; do sleep 10; done
./tangent finite.bin 0 111 .1 1 107000 200 >tan1.txt &
./tangent finite.bin 0 111 .15 1 107000 200 >tan2.txt &
./tangent finite.bin 0 111 .1 1.25 107000 200 >tan3.txt &
./tangent base.bin 0 111 .1 1 107000 200 >tan4.txt &
wait'
ssh cloudml3 'cd /public-tools/r594; tar -czf - tan?.txt'|tar -xzf -
