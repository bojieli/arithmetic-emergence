set -eu
cd /public-tools/r642
export TMPDIR=$PWD
/usr/local/cuda/bin/nvcc -O3 -arch=native run.cu -o radial
test "$(nvidia-smi -i "$1" --query-gpu=memory.used --format=csv,noheader,nounits)" -lt 50
export CUDA_VISIBLE_DEVICES=$1
f=mixed_${4}_${2}_${3}
nohup ./radial "$2" "$3" 1200000 "$f.raw" <"mixed_$4.bin" >"$f.txt" 2>gpu$1.log &
echo "$1 $!" >>pids
cat pids
