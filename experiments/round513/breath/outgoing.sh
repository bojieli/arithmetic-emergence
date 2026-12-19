set -eu
tar -cf - outgoing.py |ssh cloudml3 'cd /public-tools/r513; tar -xf -; python3 outgoing.py; mkdir -p out; cd out; cp ../*.bin .; cp ../amp/run.py .; g++ -O3 -march=native -ffast-math ../amp/outgoing.cpp -o breath; OPENBLAS_NUM_THREADS=1 python3 -c "from run import *;list(ThreadPoolExecutor(6).map(run,[(f,1,.05,400,6500,e) for e in (.005,-.005) for f in (\"pure\",\"mixed\",\"weak\")]))"'
ssh cloudml3 'cd /public-tools/r513; tar -cf - out/*.npz amp/outgoing.cpp outgoing.cpp' |tar -xf -
