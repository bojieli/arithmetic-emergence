set -eu
h=$1;shift
tar cf - cube.cu init.bin | mier-connect ssh "$h" -- 'mkdir /public-tools/r675 && cd /public-tools/r675 && tar xkf - && export TMPDIR=$PWD && /usr/local/cuda/bin/nvcc -arch=native -O3 cube.cu -o cube'
