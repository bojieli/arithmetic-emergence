set -eu
cd /tmp/arith306/long
/usr/local/cuda/bin/nvcc -arch=sm_90 -O3 -std=c++17 triad.cu -o test -lcufft
for i in 6 7; do
 if [ "$i" = 6 ];then j=1;else j=2;fi
 (sed -n "${j}p" inputs.txt | CUDA_VISIBLE_DEVICES=$i ./test "$(date -u -d '2026-12-14 04:00' +%s)" > "g$i.txt" && touch "g$i.done") &
done
wait
