set -eu
shasum -a 256 -c protocol.sha256
case "$1" in 400|600) gpu=2;; *) exit 1;; esac
case "$2" in predict) dest="$1.moments";; test) dest="$1.bin";; *) exit 2;; esac
ssh cloudml "export CUDA_VISIBLE_DEVICES=$gpu; set -eu; d=\$(mktemp -d); trap 'rm -f \$d/test.cu \$d/test; rmdir \$d' EXIT; cat >\$d/test.cu; /usr/local/cuda/bin/nvcc -DBOX=$1 -arch=native -O3 \$d/test.cu -o \$d/test; \$d/test $1" <"$2.cu" >"$dest.part" 2>"$1.$2.log"
mv "$dest.part" "$dest"
