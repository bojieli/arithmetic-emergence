set -eu
tar -cf - rank.py |mier-connect ssh cloudml 'cd /public-tools/r519; tar -xf -; export OPENBLAS_NUM_THREADS=1; python3 rank.py >rank.txt; tar -cf - rank.txt grid.csv grid.log' |tar -xf -
wc -l grid.log grid.csv
head -6 rank.txt
