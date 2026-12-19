set -eu
python3 nativebuild.py
scp -O native.cpp nativetime.py cloudml3:/public-tools/r609/
mier-connect ssh cloudml3 -- 'cd /public-tools/r609; g++ -O3 -ffast-math -march=native native.cpp -o native; while [ $(ps -C seeded,late -o args=|grep -c "^./") -gt 2 ]; do sleep 10;done; OPENBLAS_NUM_THREADS=1 python3 nativetime.py'
ssh cloudml3 'cd /public-tools/r609; tar -czf - nat_mixed*.npz nat_pure_*.npz'|tar -xzf -
