set -eu
while kill -0 "$3" 2>/dev/null; do sleep 5; done
test "$(wc -l < "$2.txt")" = 7218
test "$(nvidia-smi -i "$1" --query-gpu=memory.free --format=csv,noheader,nounits)" -ge 12288
export CUDA_VISIBLE_DEVICES=$1
exec ./dense "$2.bin" <planextra >"$2.more"
