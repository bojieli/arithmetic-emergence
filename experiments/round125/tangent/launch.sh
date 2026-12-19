set -eu
case "$1" in cubic)rule=0;;edge)rule=1;;affine)rule=2;;*)exit 1;;esac
case "$2" in main|off) ;;*)exit 1;;esac
shasum -a 256 -c protocol.sha256
shasum -a 256 -c code.sha256
shasum -a 256 -c frozen.sha256
args=$(python3 held.py args "$2")
ssh cloudml "export CUDA_VISIBLE_DEVICES=2; set -eu; d=\$(mktemp -d); trap 'rm -f \$d/model.cu \$d/g; rmdir \$d' EXIT; cat >\$d/model.cu; /usr/local/cuda/bin/nvcc -DRULE=$rule -DSIDE=800 -arch=native -O3 \$d/model.cu -o \$d/g; echo '$args' | timeout ${LIMIT:-3600} \$d/g" <model.cu >"$1-$2.part" 2>"$1-$2.log"
mv "$1-$2.part" "$1-$2.bin"
