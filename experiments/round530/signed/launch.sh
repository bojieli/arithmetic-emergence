set -eu
cd /public-tools/r530
mkdir started
export OPENBLAS_NUM_THREADS=1 TMPDIR=$PWD
ln -s ../r526/evolve .
ln -s ../r526/$1.npz .
family=$1;shift
while [ $# -gt 0 ];do
 test "$(nvidia-smi -i "$1" --query-gpu=memory.used --format=csv,noheader,nounits)" -lt 30
 export CUDA_VISIBLE_DEVICES=$1
 nohup bash -c 'set -e;for mode in rest kick;do python3 -u long.py "$1" $mode "$2" 1.5 .05;done' _ "$family" "$2" >gpu$1.log 2>&1 </dev/null &
 echo $1 $! >>started/pids
 shift 2
done
