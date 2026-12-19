set -eu
COPYFILE_DISABLE=1 tar cf - last? refine.cu | mier-connect ssh cloudml -- 'cd /dev/shm/arithmetic-r1091 && mkdir final && cd final && tar xkf - && ln -s ../inputs.bin ../worker.sh . && export TMPDIR=$PWD && /usr/local/cuda/bin/nvcc -w -O3 -std=c++17 -arch=native refine.cu -o evolve && for k in 0 1 2 3;do ln -s last$k plan$k; done; sh worker.sh'
