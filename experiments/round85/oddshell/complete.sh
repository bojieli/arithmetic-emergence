set -eu
shasum -a 256 -c protocol.sha256
shasum -a 256 -c complete.sha256
case "$1" in 400) gpu=2;; *) exit 1;; esac
ssh cloudml "export CUDA_VISIBLE_DEVICES=$gpu; set -eu; d=\$(mktemp -d); trap 'rm -f \$d/test.cu \$d/test; rmdir \$d' EXIT; cat >\$d/test.cu; /usr/local/cuda/bin/nvcc -arch=native -O3 \$d/test.cu -o \$d/test; \$d/test $1" <complete.cu >"$1new.part" 2>"$1new.log"
mv "$1new.part" "$1new.bin"
