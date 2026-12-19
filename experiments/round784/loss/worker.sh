set -eu
export CUDA_VISIBLE_DEVICES=$1
while :;do
 used=$(nvidia-smi -i "$1" --query-gpu=memory.used --format=csv,noheader,nounits) && [ "$used" -lt 50 ] && break
 sleep 15
done
test ! -e "zero_$2.txt"
./radial 1 "$2" 100000000 <zero.bin >"zero_$2.txt"
test "$(wc -l <"zero_$2.txt")" -eq 20001
echo DONE
