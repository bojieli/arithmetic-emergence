set -eu
cd "$(dirname "$0")"
ssh cloudml "cd $(cat host);export OPENBLAS_NUM_THREADS=1; for mu in .00390625 .015625 .03125 .0625;do for seed in 0 1;do nohup python3 simulate.py \$mu \$seed .0625 >m\${mu}_\$seed.dat 2>&1 </dev/null & done;done"
