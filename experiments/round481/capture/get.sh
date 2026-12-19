set -eu
cat measure.py |ssh cloudml3 'cd /public-tools/r481; cat >measure.py; OPENBLAS_NUM_THREADS=1 python3 measure.py *_12000.npz *_50000.npz >features.txt'
ssh cloudml3 'cd /public-tools/r481; tar czf - features.txt feature_*.npz launch.log extra.log' | tar xzf -
