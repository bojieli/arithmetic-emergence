set -eu
while [ ! -e "$2.more" ] || [ "$(wc -l < "$2.more")" -lt 802 ];do sleep 5; done
test "$(nvidia-smi -i "$1" --query-gpu=memory.free --format=csv,noheader,nounits)" -ge 12288
export CUDA_VISIBLE_DEVICES=$1
exec ./dense "$3.bin" <"pair$4" >"$3.$4.result"
