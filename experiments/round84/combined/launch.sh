set -eu
shasum -a 256 -c protocol.sha256
for n in 400 550 800 1000 1100
do
 if test -s "$n.bin"; then continue; fi
 ssh cloudml "export CUDA_VISIBLE_DEVICES=0; set -eu; d=\$(mktemp -d); trap 'rm -f \$d/test.cu \$d/test; rmdir \$d' EXIT; cat >\$d/test.cu; /usr/local/cuda/bin/nvcc -arch=native -O3 \$d/test.cu -o \$d/test; \$d/test $n" <test.cu >"$n.part" 2>"$n.log"
 mv "$n.part" "$n.bin"
done
