set -eu
case "$2" in cubic)rule=0;;edge)rule=1;;affine)rule=2;;*)exit 1;;esac
shasum -a 256 -c protocol.sha256
shasum -a 256 -c code.sha256
case "$1" in main|off|reverse|large|sign|halfsource|halfprobe|early|late) ;;*)exit 1;;esac
side=$(python3 cases.py "$1"|head -1)
args=$(python3 cases.py "$1"|tail -1)
ssh cloudml "export CUDA_VISIBLE_DEVICES=2; set -eu; d=\$(mktemp -d); trap 'rm -f \$d/model.cu \$d/g; rmdir \$d' EXIT; cat >\$d/model.cu; /usr/local/cuda/bin/nvcc -DRULE=$rule -DSIDE=$side -arch=native -O3 \$d/model.cu -o \$d/g; echo '$args' | timeout ${LIMIT:-3600} \$d/g" <model.cu >"$2-$1.part" 2>"$2-$1.log"
mv "$2-$1.part" "$2-$1.bin"
