set -eu
tar -cf - grid.cpp grid.py predict.py cal.py journey.py lock.py run.py design.py native*.npz|mier-connect ssh cloudml 'set -e; cd /public-tools/r519; tar -xf -; export TMPDIR=$PWD; g++ -std=c++17 -O3 -march=native grid.cpp -o grid; nohup env OPENBLAS_NUM_THREADS=1 python3 grid.py >grid.log 2>&1 </dev/null & echo $!'
