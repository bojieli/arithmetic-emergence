set -eu
tar -cf - ax.cu -C ../../round466/native native_0.407_4.npz native_0.394591845_4.npz | mier-connect ssh cloudml 'cd /public-tools/r497; tar -xf -; export TMPDIR=$PWD; /usr/local/cuda/bin/nvcc -O3 -arch=native ax.cu -o ax'
