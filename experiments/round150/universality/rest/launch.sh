set -eu
shasum -a 256 -c protocol.sha256
shasum -a 256 -c code.sha256
case "$1" in full[12]|blend[12]|full[12]large|blend[12]large|off[12]|full1single|blend1single|blend2half) ;;*)exit 1;;esac
options=$(python3 strong.py "$1"|head -1)
args=$(python3 strong.py "$1"|tail -1)
key=$1
set -- $options
ssh cloudml "export CUDA_VISIBLE_DEVICES=2; set -eu; d=\$(mktemp -d); trap 'rm -f \$d/model.cu \$d/g; rmdir \$d' EXIT; cat >\$d/model.cu; /usr/local/cuda/bin/nvcc -DRULE=2 -DSIDE=$1 -DMIRROR=$2 -DBLEND=$3 -DSEXTIC=1 -DREF=$4 -arch=native -O3 \$d/model.cu -o \$d/g; echo '$args' | timeout ${LIMIT:-3600} \$d/g" <../../../round131/refined/model.cu >"$key.part" 2>"$key.log"
mv "$key.part" "$key.bin"
