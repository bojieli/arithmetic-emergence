set -eu
ssh cloudml3 'mkdir -p /public-tools/r513; cd /public-tools/r513; cp ../r501/*.bin .; cp ../r501/sim.cpp .'
tar -cf - build.py run.py |ssh cloudml3 'cd /public-tools/r513; tar -xf -; python3 build.py; g++ -O3 -march=native -ffast-math breath.cpp -o breath; OPENBLAS_NUM_THREADS=1 python3 run.py'
ssh cloudml3 'cd /public-tools/r513; tar -cf - breath.cpp *2400_0.npz' |tar -xf -
