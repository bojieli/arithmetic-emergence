set -eu
shasum -a 256 -c protocol.sha256
ssh -o BatchMode=yes cloudml 'set -eu; export CUDA_VISIBLE_DEVICES=0; d=$(mktemp -d); trap "rm -f $d/slab.cu $d/test; rmdir $d" EXIT; cat >$d/slab.cu; for f in 4; do /usr/local/cuda/bin/nvcc -DF=$f -arch=native -O3 $d/slab.cu -o $d/test; for age in 281 297; do $d/test 1500 .35 4 $age -1; done; for age in $(seq 281 2 311); do $d/test 1500 .35 4 $age 1; done; done' <slab.cu >samples.txt.part
mv samples.txt.part samples.txt
