set -eu
gpu=$1;m=$2;k=$3;job=$4
export CUDA_VISIBLE_DEVICES=$gpu
while :;do used=$(nvidia-smi -i "$gpu" --query-gpu=memory.used --format=csv,noheader,nounits) && [ "$used" -lt 50 ] && break;sleep 5;done
case "$job" in
 *_fine) h=.004;dt=.25;tag=${job%_fine};;
 *) h=.002;dt=.5;tag=$job;;
esac
run_case(){
 name=${m}_${k}_${job}_$h.dat
 python3 input.py "$m" "$k" "$tag" "$h" | ./fly "$h" 0 1 .03 "$dt" >"$name.tmp"
 test "$(wc -c <"$name.tmp")" = 1944000
 mv "$name.tmp" "$name"
}
run_case
if test "$dt" = .5;then h=.004;run_case;fi
echo DONE
