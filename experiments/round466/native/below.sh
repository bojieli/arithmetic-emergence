set -eu
cat below.py |ssh cloudml3 'cd /public-tools/r466; cat >below.py; OPENBLAS_NUM_THREADS=1 python3 below.py|tee below.log'
ssh cloudml3 'cd /public-tools/r466; tar -cf - below*log below_0.4085_4.npz d_below*.npz' |tar -xf -
