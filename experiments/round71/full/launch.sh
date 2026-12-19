set -eu
shasum -a 256 -c protocol.sha256
ssh -o BatchMode=yes cloudml 'set -eu; export CUDA_VISIBLE_DEVICES=2; d=$(mktemp -d); trap "rm -f $d/slab.cu $d/test; rmdir $d" EXIT; cat >$d/slab.cu; for f in 4; do /usr/local/cuda/bin/nvcc -DF=$f -arch=native -O3 $d/slab.cu -o $d/test; for pair in "283 .35" "303 .23" "289 .40"; do set -- $pair; for v in 0 $2; do $d/test 1500 $v 4 $1; done; done; done' <slab.cu >samples.txt.part
mv samples.txt.part samples.txt
