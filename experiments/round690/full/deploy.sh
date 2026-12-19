set -eu
h=$1
tar cf - cube.cu init.bin|mier-connect ssh "$h" -- 'mkdir /public-tools/r690 && cd /public-tools/r690 && tar xkf - && export TMPDIR=$PWD && /usr/local/cuda/bin/nvcc -O3 -std=c++17 -arch=native cube.cu -o cube'
