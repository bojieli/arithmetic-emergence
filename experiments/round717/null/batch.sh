set -eu
cd /public-tools/r717
export TMPDIR=$PWD CUDA_VISIBLE_DEVICES=$1
/usr/local/cuda/bin/nvcc -O3 -arch=native run.cu -o radial
nohup sh -ec 'for f in "$1";do
 while :;do used=$(nvidia-smi -i "$CUDA_VISIBLE_DEVICES" --query-gpu=memory.used --format=csv,noheader,nounits) && [ "$used" -lt 50 ] && break;sleep 6;done
 test ! -e "${f}_.05.raw";./radial .05 500000 1 "${f}_.05.raw" <"$f.bin" >"${f}_.05.out" 2>"${f}_.05.log"
done' runner "$2" </dev/null >runner.log 2>&1 &
echo "$1 $!" >pids;cat pids
