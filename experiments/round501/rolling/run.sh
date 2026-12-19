set -eu
tar -cf - sim.cpp prep.py jobs.py | ssh cloudml3 'cd /public-tools/r501; tar -xf -; export OPENBLAS_NUM_THREADS=1; python3 prep.py && g++ -O3 -ffast-math -march=native sim.cpp -o sim && python3 jobs.py |tee run.log'
ssh cloudml3 'cd /public-tools/r501; tar -cf - pure*.npz mixed*.npz weak*.npz run.log' |tar -xf -
