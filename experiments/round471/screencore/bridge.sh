set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
printf '6\n8\n'|xargs -P2 -n1 sh -c 'python3 bridge.py "$1" > bridge$1.log; if [ -f "mbridge${1}_0.33.npz" ];then python3 additional.py iso mass mbridge$1 0.33 >> bridge$1.log;fi' _
