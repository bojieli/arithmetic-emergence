set -eu
gpu=$1;m=$2;k=$3;job=$4
export CUDA_VISIBLE_DEVICES=$gpu
while :;do used=$(nvidia-smi -i "$gpu" --query-gpu=memory.used --format=csv,noheader,nounits) && [ "$used" -lt 50 ] && break;sleep 5;done
for h in .016 .008 .004 .002;do
 name=${m}_${k}_${job}_$h.dat
 python3 input.py "$m" "$k" "$job" "$h" | ./fly "$h" 0 1 .03 .5 >"$name.tmp"
 test "$(wc -c <"$name.tmp")" = 1944000
 mv "$name.tmp" "$name"
done
echo DONE
