set -eu
shasum -a 256 -c protocol.sha256
shasum -a 256 -c code.sha256
options=$(python3 config.py "$1"|head -1)
args=$(python3 config.py "$1"|tail -1)
key=$1
set -- $options
ssh cloudml "export CUDA_VISIBLE_DEVICES=2; set -eu; d=\$(mktemp -d); trap 'rm -f \$d/model.cu \$d/g; rmdir \$d' EXIT; cat >\$d/model.cu; /usr/local/cuda/bin/nvcc -DRULE=2 -DSIDE=$1 -DMIRROR=$2 -DBLEND=1 -DSEXTIC=1 -DREF=$3 -DSPECTRAL=$4 -arch=native -O3 \$d/model.cu -o \$d/g; echo '$args' | timeout ${LIMIT:-3600} \$d/g" <model.cu >"$key.part" 2>"$key.log"
mv "$key.part" "$key.bin"
