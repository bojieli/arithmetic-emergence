set -eu
shasum -a 256 -c protocol.sha256
ssh -o BatchMode=yes cloudml 'set -eu; export CUDA_VISIBLE_DEVICES=2; d=$(mktemp -d); trap "rm -f $d/slab.cu $d/test; rmdir $d" EXIT; cat >$d/slab.cu; for f in 4; do /usr/local/cuda/bin/nvcc -DF=$f -arch=native -O3 $d/slab.cu -o $d/test; for v in 0 .23 .27 .35 -.35 .40 .45; do $d/test 1500 $v 4 60; done; for age in 54 66; do for v in 0 .23 .35; do $d/test 1500 $v 4 $age; done; done; done' <slab.cu >samples.txt.part
mv samples.txt.part samples.txt
