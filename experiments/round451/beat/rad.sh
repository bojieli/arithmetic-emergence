set -eu
ssh cloudml3 'mkdir -p /public-tools/r451'
tar -cf - rad.py -C ../../round406/lift evolve.cpp | ssh cloudml3 "cd /public-tools/r451; tar -xf -"
ssh cloudml3 'cd /public-tools/r451; cp ../r410/sol*.npz .; OPENBLAS_NUM_THREADS=1 python3 rad.py'
ssh cloudml3 "cd /public-tools/r451; tar -cf - obs*.npz" | tar -xf -
