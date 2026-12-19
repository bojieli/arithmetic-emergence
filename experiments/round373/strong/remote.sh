set -eu
d=$(ssh cloudml2 'mktemp -d /tmp/matched373.XXXXXXXX');echo "$d"
src=../../round372/canonical
if [ "$1" = 2 ];then src=../species;fi
tar cf - launch.py protocol.md -C "$src" profile.py baseline.py vary.cu |ssh cloudml2 "cd '$d' && tar xf - 2>/dev/null && export OPENBLAS_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=$2 END=1797229380 && python3 profile.py >profiles && /usr/local/cuda/bin/nvcc -arch=native -O3 vary.cu -o vary && python3 launch.py $1 >log 2>&1"
ssh cloudml2 "cd '$d' && tar czf - t*.json t*.dat" |tar xzf -
