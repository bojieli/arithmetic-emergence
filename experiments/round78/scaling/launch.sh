set -eu
shasum -a 256 -c protocol.sha256
case "$1" in 800) gpu=2;; *) gpu=0;; esac
ssh cloudml "export CUDA_VISIBLE_DEVICES=$gpu; set -eu; d=\$(mktemp -d); trap 'rm -f \$d/test.cu \$d/test; rmdir \$d' EXIT; cat >\$d/test.cu; /usr/local/cuda/bin/nvcc -arch=native -O3 \$d/test.cu -o \$d/test; \$d/test $1 $2 $3" <test.cu >"$1-$2.part" 2>"$1-$2.log"
mv "$1-$2.part" "$1-$2.bin"
