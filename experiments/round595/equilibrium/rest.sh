set -eu
send(){
 host=$1;profiles=$2;shift 2
 mier-connect ssh "$host" -- 'mkdir /public-tools/r595'
 files=''
 for p in $profiles;do files="$files ../../round594/static/$p.npz";done
 scp -O lane.sh long.py evolve.cu $files "$host:/public-tools/r595/"
 mier-connect ssh "$host" -- "cd /public-tools/r595 && sh lane.sh $*"
}
send cloudml3 weak 3 weak rest 0 &
mier-connect ssh cloudml4 -- 'cd /public-tools/r595 && test "$(nvidia-smi -i 5 --query-gpu=memory.used --format=csv,noheader,nounits)" -lt 50 && (CUDA_VISIBLE_DEVICES=5 PYTHONPATH=/public-tools/r488/py OPENBLAS_NUM_THREADS=1 nohup python3 -u long.py pure rest 0 1.5 .05 >gpu5.log 2>&1 </dev/null & echo 5 $! >>pids)' &
wait
