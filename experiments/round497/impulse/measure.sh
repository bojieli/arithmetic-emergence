set -eu
tar -cf - meas.py meas.cu |mier-connect ssh cloudml 'cd /public-tools/r497; tar -xf -; export TMPDIR=$PWD; /usr/local/cuda/bin/nvcc -O3 -arch=native meas.cu -o meas; tail -3 long2.log; tail -3 long3.log; du -sh .'
