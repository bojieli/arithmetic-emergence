set -eu
python3 stability.py >stencil.txt
tar -cf - C.bin tangent.cpp tangent.py |ssh cloudml3 'cd /public-tools/r609; tar -xf -'
mier-connect ssh cloudml3 -- 'cd /public-tools/r609; g++ -O3 -march=native -ffast-math tangent.cpp -o tangent; while [ $(ps -C run -o args=|grep -c "^./run ") -gt 2 ]; do sleep 10; done; python3 tangent.py'
ssh cloudml3 'cd /public-tools/r609; tar -czf - tan*.txt'|tar -xzf -
