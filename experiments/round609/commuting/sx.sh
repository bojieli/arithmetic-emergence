set -eu
mier-connect ssh cloudml3 -- 'cd /public-tools/r609; while [ $(ps -C native,symcorr,swaptan -o args=|grep -c "^./") -gt 5 ];do sleep 15;done
./swaprun 2 .1 1 200 5000000 0 >swx_q2.txt &
./swaprun 1 .1 1 200 5000000 0 >swx_q1.txt &
./swaprun 1 .05 1 200 4000000 0 >swx_half.txt &
wait'
ssh cloudml3 'cd /public-tools/r609; tar -czf - swx_*.txt'|tar -xzf -
