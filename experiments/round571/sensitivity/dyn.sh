set -eu
python3 build.py
ssh cloudml3 'mkdir -p /public-tools/r571; cd /public-tools/r571; cp ../r501/*.bin .'
tar -cf - dyn.py speed.cpp|ssh cloudml3 'cd /public-tools/r571; tar -xf -; g++ -O3 -march=native -ffast-math speed.cpp -o speed; OPENBLAS_NUM_THREADS=1 python3 dyn.py'
ssh cloudml3 'cd /public-tools/r571; tar -cf - *_0.0*.npz'|tar -xf -
