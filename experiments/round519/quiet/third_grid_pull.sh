set -eu
tar -cf - third_grid_score.py|mier-connect ssh cloudml 'cd /public-tools/r519/triple; tar -xf -; OPENBLAS_NUM_THREADS=1 python3 third_grid_score.py; tar -cf - C.csv thirdgrid.log'|tar -xf -
