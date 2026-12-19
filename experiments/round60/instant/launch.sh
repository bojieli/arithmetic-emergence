set -eu
shasum -a 256 -c protocol.sha256
ssh -o BatchMode=yes cloudml 'set -eu; export CUDA_VISIBLE_DEVICES=2; d=$(mktemp -d); trap "rm -f $d/test.cu $d/test; rmdir $d" EXIT; cat >$d/test.cu; /usr/local/cuda/bin/nvcc -arch=native -O3 $d/test.cu -o $d/test; for speed in .35 .27;do $d/test 150 10 $speed;done' <test.cu >samples.part
mv samples.part samples.txt
