set -eu
cd /public-tools/r545
mkdir started
export PYTHONPATH=/public-tools/r488/py TMPDIR=$PWD OPENBLAS_NUM_THREADS=1
/usr/local/cuda/bin/nvcc -arch=native -O3 evolve.cu -o evolve
for family in mixed pure;do ln -s ../r528/$family.npz .;done
for i in 2 3 6 7;do
 test "$(nvidia-smi -i "$i" --query-gpu=memory.used --format=csv,noheader,nounits)" -lt 50
 export CUDA_VISIBLE_DEVICES=$i
 family=mixed;mode=rest
 if [ "$i" -lt 4 ];then family=pure;fi
 if [ $((i%2)) = 1 ];then mode=kick;fi
 nohup python3 -u long.py "$family" "$mode" 0 1.5 .05 >gpu$i.log 2>&1 </dev/null &
 echo $i $! >>started/pids
done
