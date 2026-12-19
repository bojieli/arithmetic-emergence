set -eu
export TMPDIR=$PWD
/usr/local/cuda/bin/nvcc -O3 -arch=native wave.cu -o wave
while [ $# -gt 0 ];do
 export CUDA_VISIBLE_DEVICES=$1
 nohup sh -ec 'while :;do used=$(nvidia-smi -i "$CUDA_VISIBLE_DEVICES" --query-gpu=memory.used --format=csv,noheader,nounits) && [ "$used" -lt 50 ] && break;sleep 5;done
 for s in "$@";do for h in .008 .004 .002 .001;do f=$s;./wave "$h" <"$f.bin" >"${f}_$h.dat";done;done' runner "$2" "$3" >gpu$1.log 2>&1 </dev/null &
 echo "$1 $! $2" >>pids
 shift 3
done
cat pids
