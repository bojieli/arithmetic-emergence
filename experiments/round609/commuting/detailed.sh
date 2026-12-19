set -eu
python3 verify.py
tar -cf - verify.cpp detailed.py |ssh cloudml3 'cd /public-tools/r609; tar -xf -'
mier-connect ssh cloudml3 -- 'cd /public-tools/r609; g++ -O3 -march=native -ffast-math verify.cpp -o verify; while [ $(ps -C extra -o args=|grep -c "^./extra ") -gt 2 ];do sleep 10;done; python3 detailed.py'
ssh cloudml3 'cd /public-tools/r609; tar -czf - check*.txt'|tar -xzf -
