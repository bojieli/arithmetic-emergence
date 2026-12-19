set -eu
shasum -a 256 -c protocol.sha256
for amp in .01 .005;do
 ssh -o BatchMode=yes cloudml 'set -eu; export CUDA_VISIBLE_DEVICES=2; d=$(mktemp -d); trap "rm -f $d/test.cu $d/test; rmdir $d" EXIT; cat >$d/test.cu; /usr/local/cuda/bin/nvcc -arch=native -O3 -DINPUT='"$amp"' $d/test.cu -o $d/test; $d/test 200 10 .27' <test.cu >"$amp.part"
 mv "$amp.part" "samples$amp.txt"
done
