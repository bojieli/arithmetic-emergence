set -eu
gpu=${1:?assigned slot required}
export CUDA_VISIBLE_DEVICES=$gpu OPENBLAS_NUM_THREADS=1
used=$(nvidia-smi -i "$gpu" --query-gpu=memory.used --format=csv,noheader,nounits)
[ "$used" -lt 20 ] || exit 3
umask 077
nohup sh sweep.sh >log 2>&1 </dev/null & echo $!
