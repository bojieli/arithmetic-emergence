set -eu
python3 prepare.py
mier-connect ssh cloudml3 -- 'mkdir -p /public-tools/r609'
tar -cf - run.cpp *.bin radial.py |ssh cloudml3 'cd /public-tools/r609; tar -xf -'
mier-connect ssh cloudml3 -- 'cd /public-tools/r609; g++ -O3 -march=native -ffast-math run.cpp -o run; OPENBLAS_NUM_THREADS=1 python3 radial.py'
ssh cloudml3 'cd /public-tools/r609; tar -czf - *.npz'|tar -xzf -
