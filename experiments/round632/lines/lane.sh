set -eu
cd /public-tools/r632
export TMPDIR=$PWD
/usr/local/cuda/bin/nvcc -O3 -arch=native run.cu -o radial
while [ $# -gt 0 ];do
 test "$(nvidia-smi -i "$1" --query-gpu=memory.used --format=csv,noheader,nounits)" -lt 50
 export CUDA_VISIBLE_DEVICES=$1
 f=${2}_${4}
 nohup ./radial 1 "$3" 6000000 "${f}_$3" <"$f.bin" >"${f}_$3.txt" 2>gpu$1.log &
 echo "$1 $!" >>pids
 shift 4
done
cat pids
