set -eu
cat score.py |ssh cloudml3 'cd /public-tools/r466; cat >score.py; OPENBLAS_NUM_THREADS=1 python3 score.py >score.txt'
ssh cloudml3 'cd /public-tools/r466; tar -cf - *.log score.txt native*.npz fine*.npz d_fine_*15000.npz match*.npz'|tar -xf -
