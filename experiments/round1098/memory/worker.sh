set -eu
export TMPDIR=$PWD
/usr/local/cuda/bin/nvcc -w -std=c++17 -O3 -arch=native dense.cu -lcublas -o dense
i=0
for name in native dilation abelian generic;do
 test "$(nvidia-smi -i "$i" --query-gpu=memory.free --format=csv,noheader,nounits)" -ge 12288
 CUDA_VISIBLE_DEVICES=$i nohup ./dense "$name.bin" <plan >"$name.txt" 2>"$name.log" &
 echo "$i $name $!" >>pids
 i=$((i+1))
done
cat pids
