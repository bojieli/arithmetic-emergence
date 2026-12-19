set -eu
ssh cloudml3 'mkdir -p /public-tools/r466'
tar -cf - radial.py sol1.0.npz balance.py weak.cpp|ssh cloudml3 'cd /public-tools/r466; tar -xf -; export OPENBLAS_NUM_THREADS=1; python3 balance.py .5 500 3 base |tee base.log'
