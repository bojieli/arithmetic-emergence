set -eu
shasum -a 256 -c protocol.sha256
case "$1" in 5|10|20|40) off=0;; *) exit 1;; esac
ssh cloudml "export CUDA_VISIBLE_DEVICES=2; set -eu; d=\$(mktemp -d); trap 'rm -f \$d/test.cu \$d/test; rmdir \$d' EXIT; cat >\$d/test.cu; /usr/local/cuda/bin/nvcc -DBOX=400 -DSEP=$1 -DOFFSET=$off -arch=native -O3 \$d/test.cu -o \$d/test; \$d/test $1" <test.cu >"$1.part" 2>"$1.log"
mv "$1.part" "$1.bin"
