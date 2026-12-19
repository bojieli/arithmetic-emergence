set -eu
cd /public-tools/r693
export TMPDIR=$PWD
/usr/local/cuda/bin/nvcc -O3 -arch=native run.cu -o radial
while [ $# -gt 0 ];do
 g=$1;f=${2}_1e-05;shift 2
 export CUDA_VISIBLE_DEVICES=$g
 test ! -e "${f}_.025.txt"
 nohup sh -c 'while :;do used=$(nvidia-smi -i "$CUDA_VISIBLE_DEVICES" --query-gpu=memory.used --format=csv,noheader,nounits) && [ "$used" -lt 50 ] && break; sleep 10;done;exec ./radial 1 .025 10000000' <"$f.bin" >"${f}_.025.txt" 2>gpu$g.log &
 echo "$g $! $f" >>pids
done
cat pids
