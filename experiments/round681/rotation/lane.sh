set -eu
cd /public-tools/r681
export TMPDIR=$PWD
/usr/local/cuda/bin/nvcc -O3 -arch=native run.cu -o radial
while [ $# -gt 0 ];do
 g=$1;f=${2}_1e-05;shift 2
 export CUDA_VISIBLE_DEVICES=$g
 test ! -e "${f}_.05.txt"
 export prev=$(awk -v g="$g" '$1==g{print $2}' ../r678/pids)
 test -n "$prev"
 nohup sh -c 'while kill -0 $prev 2>/dev/null;do sleep 12;done;while :;do used=$(nvidia-smi -i "$CUDA_VISIBLE_DEVICES" --query-gpu=memory.used --format=csv,noheader,nounits) && [ "$used" -lt 50 ] && break; sleep 10;done;exec ./radial 1 .05 10000000' <"$f.bin" >"${f}_.05.txt" 2>gpu$g.log &
 echo "$g $! $f" >>pids
done
cat pids
