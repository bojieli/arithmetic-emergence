set -eu
ssh cloudml3 'cd /public-tools/r513; sed "s/3205/5210/g" amp/breath.cpp >amp/wide.cpp; cd amp; g++ -O3 -march=native -ffast-math wide.cpp -o breath; OPENBLAS_NUM_THREADS=1 python3 -c "from run import *;list(ThreadPoolExecutor(6).map(run,[(f,1,.05,1300,2110,e) for e in (.005,-.005) for f in (\"pure\",\"mixed\",\"weak\")]))"'
ssh cloudml3 'cd /public-tools/r513; tar -cf - amp/*2110*.npz amp/wide.cpp'|tar -xf -
