set -eu
for i in 0 1 2 3; do
 test "$(nvidia-smi -i "$i" --query-gpu=memory.free --format=csv,noheader,nounits)" -ge 12288
 CUDA_VISIBLE_DEVICES=$i nohup ./evolve <plan$i >lane$i.txt 2>log$i &
 echo "$i $!" >>pids
done
cat pids
