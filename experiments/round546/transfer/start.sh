set -eu
cd /public-tools/r546
mkdir started
export OPENBLAS_NUM_THREADS=1 TMPDIR=$PWD
ln -s ../r526/evolve .
ln -s ../r526/$1.npz .
family=$1;shift
while [ $# -gt 0 ];do
 test "$(nvidia-smi -i "$1" --query-gpu=memory.used --format=csv,noheader,nounits)" -lt 50
 export CUDA_VISIBLE_DEVICES=$1
 nohup python3 -u long.py "$family" "$2" "$3" 1.5 .05 >gpu$1.log 2>&1 </dev/null &
 echo $1 $! >>started/pids
 shift 3
done
