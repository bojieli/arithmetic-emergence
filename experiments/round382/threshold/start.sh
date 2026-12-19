set -eu
r=$1
d=$(ssh cloudml2 'mktemp -d /public-tools/threshold382.XXXXXXXX')
echo "$d" >host$r
g=$((r+3))
src=$(cat ../../round381/project/host$r)
ssh cloudml "cd $src && tar cf - intervene.cu profile20.bin" |ssh cloudml2 "cd $d && tar xf -"
COPYFILE_DISABLE=1 tar cf - protocol.md scan.py |ssh cloudml2 "cd $d && tar xf - 2>/dev/null && test \$(nvidia-smi -i $g --query-gpu=memory.used --format=csv,noheader,nounits) -lt 10 && export CUDA_VISIBLE_DEVICES=$g OPENBLAS_NUM_THREADS=1 && { nohup bash -ec '/usr/local/cuda/bin/nvcc -arch=native -O3 intervene.cu -o intervene; python3 scan.py $r' >log 2>&1 </dev/null & }"
