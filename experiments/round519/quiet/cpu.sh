set -eu
tar -cf - perturb.cpp predict.py cal.py journey.py lock.py run.py design.py native*.npz|mier-connect ssh cloudml 'set -e; cd /public-tools/r519; tar -xf -; export TMPDIR=$PWD; g++ -std=c++17 -O3 -march=native perturb.cpp -o perturb; nohup env OPENBLAS_NUM_THREADS=1 python3 predict.py >cpu.log 2>&1 </dev/null & echo $!'
