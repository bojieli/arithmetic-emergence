set -eu
tar -cf - fine.py grid.py predict.py |mier-connect ssh cloudml 'set -e; cd /public-tools/r519; tar -xf -; mkdir -p fine; cd fine; cp ../*.py ../native*.npz ../selected.txt ../grid .; nohup env OPENBLAS_NUM_THREADS=1 python3 fine.py >fine.log 2>&1 </dev/null & echo $!'
