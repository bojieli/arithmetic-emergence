set -eu
r=$1
d=$(ssh cloudml2 'mktemp -d /public-tools/restore383.XXXXXXXX')
echo "$d" >host$r
g=$((r+3))
src=$(cat ../../round382/threshold/host$r)
COPYFILE_DISABLE=1 tar cf - protocol.md generate.py run.py |ssh cloudml2 "cd $d && tar xf - 2>/dev/null && cp $src/intervene.cu $src/profile20.bin . && test \$(nvidia-smi -i $g --query-gpu=memory.free --format=csv,noheader,nounits) -gt 65000 && export CUDA_VISIBLE_DEVICES=$g OPENBLAS_NUM_THREADS=1 && { nohup bash -ec 'python3 generate.py; /usr/local/cuda/bin/nvcc -arch=native -O3 restore.cu -o restore; python3 run.py $r' >log 2>&1 </dev/null & }"
