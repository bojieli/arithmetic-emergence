set -eu
shasum -a 256 -c protocol.sha256
ssh -o BatchMode=yes cloudml 'set -eu; export CUDA_VISIBLE_DEVICES=2; d=$(mktemp -d); trap "rm -f $d/slab.cu $d/test; rmdir $d" EXIT; cat >$d/slab.cu; /usr/local/cuda/bin/nvcc -arch=native -O3 $d/slab.cu -o $d/test; for k in 1 .25 2; do $d/test 1000 $k; done' <slab.cu >samples.txt.part
mv samples.txt.part samples.txt
