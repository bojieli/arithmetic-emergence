set -eu
shasum -a 256 -c protocol.sha256
case "$1" in 30|40) ;; *) exit 1;; esac
case "$2" in 400) phases=8;; 800) phases=1;; *) exit 1;; esac
base="$1-$2"
ssh cloudml "export CUDA_VISIBLE_DEVICES=2; set -eu; d=\$(mktemp -d); trap 'rm -f \$d/test.cu \$d/test; rmdir \$d' EXIT; cat >\$d/test.cu; /usr/local/cuda/bin/nvcc -DBOX=400 -DSIDE=$2 -DPHASES=$phases -DSEP=$1 -DOFFSET=0 -arch=native -O3 \$d/test.cu -o \$d/test; timeout ${LIMIT:-3600} \$d/test" <test.cu >"$base.part" 2>"$base.log"
mv "$base.part" "$base.bin"
