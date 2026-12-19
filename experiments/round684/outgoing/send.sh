set -eu
tar cf - run.cu *.bin | mier-connect ssh "$1" -- 'mkdir /public-tools/r684 && cd /public-tools/r684 && tar xkf - && export TMPDIR=$PWD && /usr/local/cuda/bin/nvcc -O3 -arch=native run.cu -o radial'
