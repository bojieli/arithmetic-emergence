set -eu
ssh cloudml3 'mkdir -p /public-tools/r582/data'
tar -cf - batch.py red*.bin reduce.cpp |ssh cloudml3 'cd /public-tools/r582; tar -xf -; g++ -O3 -ffast-math -march=native -fopenmp-simd reduce.cpp -o reduce; python3 batch.py pilot; python3 batch.py main'
ssh cloudml3 'cd /public-tools/r582; tar -cf - data/*.txt'|tar -xf -
