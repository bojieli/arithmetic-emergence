set -eu
shasum -a 256 -c protocol.sha256
ssh -o BatchMode=yes cloudml 'set -eu; export CUDA_VISIBLE_DEVICES=2; d=$(mktemp -d); trap "rm -f $d/test.cu $d/test; rmdir $d" EXIT; cat >$d/test.cu; for R in 4 6 8;do /usr/local/cuda/bin/nvcc -arch=native -DRADIUS=$R -O3 $d/test.cu -o $d/test; for mode in 0 1;do $d/test 1000 $mode; done; done' <capture.cu >samples.part
mv samples.part samples.txt
