set -eu
python3 build.py
ssh cloudml3 'mkdir -p /public-tools/r594; cd /public-tools/r594; cp ../r501/*.bin .'
tar -cf - radial.py test.cpp prep.py alt_*_1000_4.npz |ssh cloudml3 'cd /public-tools/r594; tar -xf -; g++ -O3 -march=native -ffast-math test.cpp -o test; python3 prep.py; OPENBLAS_NUM_THREADS=1 python3 radial.py'
ssh cloudml3 'cd /public-tools/r594; tar -czf - *_1000.npz *_6500.npz'|tar -xzf -
