set -eu
cd /public-tools/r536
mkdir started
export OPENBLAS_NUM_THREADS=1 TMPDIR=$PWD
ln -s ../r530/evolve .
ln -s ../r530/$1.npz .
family=$1;shift
while [ $# -gt 0 ];do
 export CUDA_VISIBLE_DEVICES=$1
 pid=$(awk -v id="$1" '$1==id {print $2}' ../r530/started/pids)
 test -n "$pid"
 nohup bash -c 'set -e
 while [ "$(readlink /proc/$3/cwd)" = /public-tools/r530 ];do sleep 5;done
 test -s ../r530/"${1}_kick_${4}_2100_1.5_0.05_70.npz"
 test "$(nvidia-smi -i "$CUDA_VISIBLE_DEVICES" --query-gpu=memory.used --format=csv,noheader,nounits)" -lt 50
 for mode in rest kick;do python3 -u long.py "$1" $mode "$2" 1.5 .05;done' _ "$family" "$2" "$pid" "$3" >gpu$1.log 2>&1 </dev/null &
 echo $1 $! >>started/pids
 shift 3
done
