set -eu
cat balance.py|ssh cloudml3 'cd /public-tools/r466; cat >balance.py; export OPENBLAS_NUM_THREADS=1; python3 balance.py .25 500 4 fine >fine.log & python3 balance.py .5 1000 4 wide >wide.log & python3 balance.py .5 500 5 near >near.log & wait'
