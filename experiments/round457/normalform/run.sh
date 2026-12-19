set -eu
ssh cloudml3 'mkdir -p /public-tools/r457'
tar -cf - evolve.py -C ../../round406/lift evolve.cpp -C ../../round451/beat rad.py | ssh cloudml3 'cd /public-tools/r457; tar -xf -; cp ../r410/sol*.npz .; OPENBLAS_NUM_THREADS=1 python3 evolve.py'
ssh cloudml3 'cd /public-tools/r457; tar -cf - r*.npz'|tar -xf -
