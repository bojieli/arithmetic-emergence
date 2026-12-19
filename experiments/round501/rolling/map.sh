set -eu
cat map.py|ssh cloudml3 'cd /public-tools/r501; cat >map.py; OPENBLAS_NUM_THREADS=1 python3 map.py|tee map.log'
ssh cloudml3 'cd /public-tools/r501; tar -cf - *map*.npz map.log map.cpp'|tar -xf -
