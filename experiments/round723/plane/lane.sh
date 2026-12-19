set -eu
export TMPDIR=$PWD
/usr/local/cuda/bin/nvcc -O3 -arch=native plane.cu -o plane
while [ $# -gt 0 ];do
 export CUDA_VISIBLE_DEVICES=$1
 nohup sh -ec 'while :;do used=$(nvidia-smi -i "$CUDA_VISIBLE_DEVICES" --query-gpu=memory.used --format=csv,noheader,nounits) && [ "$used" -lt 50 ] && break;sleep 5;done
 for n in 125 250 500 1000;do for tag in "$@";do ./plane "$n" "${tag%?}" "${tag#?}" <init.bin >"${tag}_$n.dat";done;done' runner "$2" $3 >gpu$1.log 2>&1 </dev/null &
 echo "$1 $! $2 $3" >>pids
 shift 3
done
cat pids
