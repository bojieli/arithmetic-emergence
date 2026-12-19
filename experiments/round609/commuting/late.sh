set -eu
python3 late.py
scp -O late.cpp latetrial.py cloudml3:/public-tools/r609/
mier-connect ssh cloudml3 -- 'cd /public-tools/r609; g++ -march=native -O3 -ffast-math late.cpp -o late; while [ $(ps -C out -o args=|grep -c "^./out ") -gt 2 ];do sleep 10;done; OPENBLAS_NUM_THREADS=1 python3 latetrial.py'
ssh cloudml3 'cd /public-tools/r609; tar -czf - late*.npz'|tar -xzf -
