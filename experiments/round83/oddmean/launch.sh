set -eu
shasum -a 256 -c protocol.sha256
ssh cloudml "export CUDA_VISIBLE_DEVICES=2; set -eu; d=\$(mktemp -d); trap 'rm -f \$d/test.cu \$d/test; rmdir \$d' EXIT; cat >\$d/test.cu; /usr/local/cuda/bin/nvcc -arch=native -O3 \$d/test.cu -o \$d/test; \$d/test 400" <test.cu >output.tmp 2>400.part
mv 400.part 400.log
