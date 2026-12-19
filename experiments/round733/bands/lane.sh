set -eu
export TMPDIR=$PWD
/usr/local/cuda/bin/nvcc -O3 -arch=native volume.cu -o volume
while [ $# -gt 0 ];do
 export CUDA_VISIBLE_DEVICES=$1
 nohup sh -ec 'while :;do used=$(nvidia-smi -i "$CUDA_VISIBLE_DEVICES" --query-gpu=memory.used --format=csv,noheader,nounits) && [ "$used" -lt 50 ] && break;sleep 5;done
 for n in 64 128 192;do f=${1}_$n; cat init$2.bin "$f.map" |./volume "$n" "$1" "$3" >"${f}_${2}_$3.dat";done;echo DONE' runner "$2" "$3" "$4" >gpu$1.log 2>&1 </dev/null &
 echo "$1 $! $2 $3 $4" >>pids
 shift 4
done
cat pids
