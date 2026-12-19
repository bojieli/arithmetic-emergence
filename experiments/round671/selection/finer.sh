set -eu
d=/public-tools/r666/round671/selection
mier-connect ssh cloudml3 -- "mkdir -p $d"
scp -O third.py finer.py "cloudml3:$d/"
mier-connect ssh cloudml3 -- "cd $d;export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1; python3 finer.py >finer.txt"
scp -O "cloudml3:$d/finer.txt" .
