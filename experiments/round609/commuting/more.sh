set -eu
python3 extra.py
tar -cf - extra.cpp more.py |ssh cloudml3 'cd /public-tools/r609; tar -xf -'
mier-connect ssh cloudml3 -- 'cd /public-tools/r609; g++ -O3 -march=native -ffast-math extra.cpp -o extra; while [ $(ps -C tangent -o args=|grep -c "^./tangent ") -gt 2 ];do sleep 10;done; python3 more.py'
ssh cloudml3 'cd /public-tools/r609; tar -czf - extra*.txt'|tar -xzf -
