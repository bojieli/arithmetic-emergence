set -eu
tar -cf - smooth.cu motion.py|mier-connect ssh cloudml 'set -eu; cd /public-tools/r543; tar -xf -; cp ../r519/read.py .;export TMPDIR=$PWD; /usr/local/cuda/bin/nvcc -O3 -arch=native smooth.cu -o smooth'
