set -eu
cd /public-tools/r539
mkdir started
ln -s ../r528/evolve .
ln -s ../r528/mixed.npz .
export PYTHONPATH=/public-tools/r488/py TMPDIR=$PWD OPENBLAS_NUM_THREADS=1
for i in 4 5;do
 test "$(nvidia-smi -i "$i" --query-gpu=memory.used --format=csv,noheader,nounits)" -lt 50
 export CUDA_VISIBLE_DEVICES=$i
 eps=.005
 if [ "$i" = 5 ];then eps=-.005;fi
 nohup bash -c 'set -e; for mode in kick rest;do python3 -u long.py mixed $mode "$1" 1.5 .025;done' _ "$eps" >gpu$i.log 2>&1 </dev/null &
 echo $i $! >>started/pids
done
