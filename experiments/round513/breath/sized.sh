set -eu
ssh cloudml3 'cd /public-tools/r513/out; cp ../run.py .; g++ -O3 -march=native -ffast-math ../outgoing.cpp -o breath; OPENBLAS_NUM_THREADS=1 python3 -c "from run import *;list(ThreadPoolExecutor(3).map(run,[(f,1,.05,400,6500,0) for f in (\"pure\",\"mixed\",\"weak\")]))"'
ssh cloudml3 'cd /public-tools/r513; tar -cf - out/*_0.npz'|tar -xf -
