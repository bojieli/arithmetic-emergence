set -eu
python3 secondary.py
scp -O sectime.py secondary.cpp cloudml3:/public-tools/r609/
mier-connect ssh cloudml3 -- 'cd /public-tools/r609; g++ -march=native -O3 -ffast-math secondary.cpp -o secondary; while [ $(ps -C native,swaprun,symcorr -o args=|grep -c "^./") -gt 6 ];do sleep 15;done; OPENBLAS_NUM_THREADS=1 python3 sectime.py'
ssh cloudml3 'cd /public-tools/r609; tar -czf - sec_*.npz'|tar -xzf -
