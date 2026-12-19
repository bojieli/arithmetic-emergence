set -eu
cat untaper.py|ssh cloudml3 'cd /public-tools/r466; cat >untaper.py; OPENBLAS_NUM_THREADS=1 python3 untaper.py|tee untaper.log'
ssh cloudml3 'cd /public-tools/r466; tar -cf - late_*.npz'|tar -xf -
