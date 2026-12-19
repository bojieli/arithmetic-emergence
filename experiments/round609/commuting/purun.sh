set -eu
python3 purebuild.py
scp -O symcorr.cpp symcorr.py cloudml3:/public-tools/r609/
mier-connect ssh cloudml3 -- 'cd /public-tools/r609; g++ -O3 -ffast-math -march=native symcorr.cpp -o symcorr; OPENBLAS_NUM_THREADS=1 python3 symcorr.py'
ssh cloudml3 'cd /public-tools/r609; tar -czf - nat_purey*.npz'|tar -xzf -
