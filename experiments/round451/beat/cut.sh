set -eu
tar -cf - rad.py ablate.py | ssh cloudml3 "cd /public-tools/r451; tar -xf -; OPENBLAS_NUM_THREADS=1 python3 ablate.py"
ssh cloudml3 "cd /public-tools/r451; tar -cf - cut*.npz" | tar -xf -
