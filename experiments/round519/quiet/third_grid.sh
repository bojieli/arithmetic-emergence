set -eu
tar -cf - third_grid.py|mier-connect ssh cloudml 'set -e; cd /public-tools/r519; tar -xf -; mkdir -p triple; cd triple; cp ../*.py ../native*.npz ../grid .; nohup env OPENBLAS_NUM_THREADS=1 python3 third_grid.py >thirdgrid.log 2>&1 </dev/null & echo $!'
