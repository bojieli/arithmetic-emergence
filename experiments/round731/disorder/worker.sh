set -eu
gpu=$1;lane=$2
while :; do
 mem=$(nvidia-smi -i "$gpu" --query-gpu=memory.used --format=csv,noheader,nounits) && [ "$mem" -lt 50 ] && break
 sleep 5
done
export CUDA_VISIBLE_DEVICES=$gpu
mkdir -p "data$lane"
while read -r m k h kap width ratio; do
 f="data$lane/${m}_${k}_${h}_${kap}_${width}_${ratio}.dat"
 if [ -f "$f" ] && [ "$(wc -c <"$f")" -eq 324000 ]; then continue;fi
 echo "$(date -u) $f"
 ./fly "$h" "$kap" "$width" 1e-5 "$ratio" "$m" <"0_${k}.bin" >"$f.tmp"
 test "$(wc -c <"$f.tmp")" -eq 324000
 mv "$f.tmp" "$f"
done <"lane$lane.txt"
echo "$(date -u) DONE"
