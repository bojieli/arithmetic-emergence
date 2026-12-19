set -eu
COPYFILE_DISABLE=1 tar cf - back? | mier-connect ssh cloudml -- 'cd /dev/shm/arithmetic-r1098 && tar xkf - && for i in 0 1 2 3; do test "$(nvidia-smi -i "$i" --query-gpu=memory.free --format=csv,noheader,nounits)" -ge 12288; CUDA_VISIBLE_DEVICES=$i nohup ./dense strict0.bin <back$i >back$i.out 2>back$i.err & echo "$i $!" >>backpids;done;cat backpids'
