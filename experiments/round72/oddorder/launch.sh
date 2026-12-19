set -eu
shasum -a 256 -c protocol.sha256
ssh -o BatchMode=yes cloudml 'set -eu; export CUDA_VISIBLE_DEVICES=0; d=$(mktemp -d); trap "rm -f $d/slab.cu $d/test; rmdir $d" EXIT; cat >$d/slab.cu; for f in 4; do /usr/local/cuda/bin/nvcc -DF=$f -arch=native -O3 $d/slab.cu -o $d/test; for gain in 1 -1 .5 -.5 .25 -.25 .125 -.125 .0625 -.0625 .03125 -.03125; do $d/test 1500 .35 4 283 $gain; done; done' <slab.cu >samples.part
mv samples.part samples.bin
