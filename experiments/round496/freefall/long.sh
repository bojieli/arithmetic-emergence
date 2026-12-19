set -eu
case "$1" in 1|2) ;; *) exit 2;; esac
export CUDA_VISIBLE_DEVICES=$1 OPENBLAS_NUM_THREADS=1
used=$(nvidia-smi -i "$1" --query-gpu=memory.used --format=csv,noheader,nounits)
[ "$used" -lt 20 ] || { echo "slot occupied $used";exit 3; }
nohup python3 long.py "$1" >"longlog$1" 2>&1 </dev/null & echo $!
