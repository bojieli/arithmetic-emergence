set -eu
sed 's/3205/5005/g' test.cpp >wide.cpp
sed -e "s#'./test'#'./wide'#" -e 's/[(].5,.025,450[)]/(1,.05,1221)/' -e 's/Executor(6)/Executor(4)/' width.py >wide.py
tar -cf - wide.cpp wide.py |ssh cloudml3 'cd /public-tools/r594; tar -xf -'
mier-connect ssh cloudml3 -- 'cd /public-tools/r594; g++ -O3 -march=native -ffast-math wide.cpp -o wide
while [ $(ps -C test -o args=|grep -c "^./test ") -gt 0 ]; do sleep 10; done
OPENBLAS_NUM_THREADS=1 python3 wide.py'
ssh cloudml3 'cd /public-tools/r594; tar -czf - size_*1221.npz'|tar -xzf - -C width
