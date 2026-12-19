set -eu
tar -cf - build.py extra.py |ssh cloudml3 'cd /public-tools/r513; tar -xf -; python3 build.py; g++ -O3 -march=native -ffast-math breath.cpp -o breath; OPENBLAS_NUM_THREADS=1 python3 extra.py|tee extra.log'
ssh cloudml3 'cd /public-tools/r513; tar -cf - breath.cpp *6500*.npz extra.log' |tar -xf -
