set -eu
tar -cf - pieces.py pieces.cpp |mier-connect ssh cloudml 'set -e; cd /public-tools/r519; tar -xf -; mkdir -p pieces; cd pieces; cp ../*.py ../native*.npz ../pieces.cpp .;export TMPDIR=$PWD;g++ -O3 -march=native -std=c++17 -o pieces pieces.cpp; nohup env OPENBLAS_NUM_THREADS=1 python3 pieces.py >pieces.log 2>&1 </dev/null & echo $!'
