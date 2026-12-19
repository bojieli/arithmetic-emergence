set -eu
cd /public-tools/r703
export TMPDIR=$PWD
/usr/local/cuda/bin/nvcc -O3 -arch=native run.cu -o radial
while [ $# -gt 0 ]; do
 gpu=$1;f=$2;dt=$3;T=$4;shift 4
 test "$(nvidia-smi -i "$gpu" --query-gpu=memory.used --format=csv,noheader,nounits)" -lt 50
 test ! -e "${f}_$dt.raw"
 export CUDA_VISIBLE_DEVICES=$gpu
 mode=$(echo "$f"|cut -c3)
 nohup ./radial "$dt" "$T" "$mode" "${f}_$dt.raw" <"$f.bin" >"${f}_$dt.out" 2>"${f}_$dt.log" &
 echo "$gpu $! $f $dt $T" >>pids
done
cat pids
