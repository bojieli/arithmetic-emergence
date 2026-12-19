set -eu
cd /public-tools/r549
mkdir started
ln -s ../r528/evolve .
ln -s ../r528/pure.npz .
export TMPDIR=$PWD OPENBLAS_NUM_THREADS=1 PYTHONPATH=/public-tools/r488/py
for i in 0 1;do
 test "$(nvidia-smi -i "$i" --query-gpu=memory.used --format=csv,noheader,nounits)" -lt 50
 export CUDA_VISIBLE_DEVICES=$i
 mode=strong
 if [ "$i" = 1 ];then mode=rest;fi
 nohup python3 -u long.py pure "$mode" 0 1.25 .05 >gpu$i.log 2>&1 </dev/null &
 echo $i $! >>started/pids
done
