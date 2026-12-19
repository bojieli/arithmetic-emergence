set -eu
export TMPDIR=$PWD
/usr/local/cuda/bin/nvcc -O3 -arch=native volume.cu -o volume
while [ $# -gt 0 ];do
 export CUDA_VISIBLE_DEVICES=$1
 nohup sh -ec 'while :;do used=$(nvidia-smi -i "$CUDA_VISIBLE_DEVICES" --query-gpu=memory.used --format=csv,noheader,nounits) && [ "$used" -lt 50 ] && break;sleep 5;done
 for tag in "$@";do for n in 64 128 192;do f=${tag}_$n; if test $tag -gt 100;then cat init.bin "$f.map";else cat init.bin;fi |./volume "$n" "$tag" >"$f.dat";done;done' runner "$2" $3 >gpu$1.log 2>&1 </dev/null &
 echo "$1 $! $2 $3" >>pids
 shift 3
done
cat pids
