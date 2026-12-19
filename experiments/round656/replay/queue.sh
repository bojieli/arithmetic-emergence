set -eu
cd /public-tools/r656
export CUDA_VISIBLE_DEVICES=$1 TMPDIR=$PWD
for r in 642 644;do
 mkdir -p ../r$r
 /usr/local/cuda/bin/nvcc -arch=native -O3 r$r.cu -o r$r
done
while read r h dt seed T;do
 while [ "$(nvidia-smi -i "$1" --query-gpu=memory.used --format=csv,noheader,nounits)" -ge 50 ];do sleep 10;done
 f=../r$r/mixed_${seed}_${h}_${dt}
 test ! -e "$f.raw"
 ./r$r "$h" "$dt" "$T" "$f.raw" <i${r}_$seed.bin >"$f.txt"
 wc -c "$f.raw"
done <plan
