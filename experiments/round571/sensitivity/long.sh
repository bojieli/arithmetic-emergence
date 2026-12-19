set -eu
ssh cloudml3 'cd /public-tools/r571; mkdir -p weaklong; cd weaklong; cp ../weak.bin ../speed .; sed s/6500/50000/ ../dyn.py >dyn.py; OPENBLAS_NUM_THREADS=1 python3 -c "from dyn import *;list(ThreadPoolExecutor(4).map(trial,[(\"weak\",mode,R,dt) for mode,R,dt in [(\"neutral\",400,.05),(\"neutral\",750,.05),(\"neutral\",400,.025),(\"charged\",400,.05)]]))"'
ssh cloudml3 'cd /public-tools/r571; tar -cf - weaklong/*.npz'|tar -xf -
