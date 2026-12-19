set -eu
shasum -a 256 -c protocol.sha256
shasum -a 256 -c code.sha256
options=$(python3 config.py "$1"|head -1)
args=$(python3 config.py "$1"|tail -1)
key=$1
set -- $options
ssh cloudml2 "export CUDA_VISIBLE_DEVICES=$GPU;set -eu;cd /tmp/arith306/beam;d=\$(mktemp -d ./r306XXXXXX);trap 'rm -f \$d/model.cu \$d/g;rmdir \$d' EXIT;cat >\$d/model.cu;/usr/local/cuda/bin/nvcc -DSIDE=$1 -DREF=$2 -DGAMMA0=$3 -arch=sm_90 -O3 \$d/model.cu -o \$d/g;echo '$args'| timeout ${LIMIT:-6500} \$d/g" <model.cu >"$key.part" 2>"$key.log"
mv "$key.part" "$key.bin"
