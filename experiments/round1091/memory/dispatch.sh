set -eu
dest=/dev/shm/arithmetic-r1091
COPYFILE_DISABLE=1 tar cf - evolve.cu inputs.bin plan[0-3] worker.sh | mier-connect ssh cloudml -- "mkdir $dest && cd $dest && tar xkf - && export TMPDIR=\$PWD && /usr/local/cuda/bin/nvcc -O3 -std=c++17 -arch=native evolve.cu -o evolve && sh worker.sh"
