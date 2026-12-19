set -eu
cd "$(dirname "$0")"
d=$(cat host1)
COPYFILE_DISABLE=1 tar cf - probe.py probe.cu |ssh cloudml2 "cd $d && tar xf - 2>/dev/null && export CUDA_VISIBLE_DEVICES=4 OPENBLAS_NUM_THREADS=1 && /usr/local/cuda/bin/nvcc -arch=native -O3 probe.cu -o probe && python3 probe.py" >probe.txt
cat probe.txt
