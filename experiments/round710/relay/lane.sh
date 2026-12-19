set -eu
export TMPDIR=$PWD
/usr/local/cuda/bin/nvcc -O3 -arch=native run.cu -o relay
for g in 1 3;do
 export CUDA_VISIBLE_DEVICES=$g
 test "$(nvidia-smi -i $g --query-gpu=memory.used --format=csv,noheader,nounits)" -lt 50
 nohup sh -ec 'for h in .2 .1 .05; do for d in "$@";do ./relay "$d" "$h" >"${d}_$h.txt";done;done' runner $(if test "$g" = 1;then echo 280;else echo 100 180;fi) >gpu$g.log 2>&1 </dev/null &
 echo "$g $!" >>pids
done
cat pids
