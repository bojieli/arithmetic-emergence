set -eu
cd /public-tools/r703
export TMPDIR=$PWD CUDA_VISIBLE_DEVICES=$1
/usr/local/cuda/bin/nvcc -O3 -arch=native run.cu -o radial
nohup sh -ec 'for dt in .05 .025;do
 while :;do used=$(nvidia-smi -i "$CUDA_VISIBLE_DEVICES" --query-gpu=memory.used --format=csv,noheader,nounits) && [ "$used" -lt 50 ] && break;sleep 6;done
 f=$1;test ! -e "${f}_$dt.raw";./radial "$dt" 300000 "${f#??}" "${f}_$dt.raw" <"$f.bin" >"${f}_$dt.out" 2>"${f}_$dt.log"
done' runner "$2" </dev/null >runner.log 2>&1 &
echo "$1 $! $2" >pids;cat pids
