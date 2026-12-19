set -eu
cd /public-tools/r624
export TMPDIR=$PWD
/usr/local/cuda/bin/nvcc -O3 -arch=native run.cu -o radial
while [ $# -gt 0 ];do
 test "$(nvidia-smi -i "$1" --query-gpu=memory.used --format=csv,noheader,nounits)" -lt 50
 export CUDA_VISIBLE_DEVICES=$1
 f=${2}_1e-05
 nohup ./radial .5 "$3" 1500000 <"$f.bin" >"${f}_$3.txt" 2>gpu$1.log &
 echo "$1 $!" >>pids
 shift 3
done
cat pids
