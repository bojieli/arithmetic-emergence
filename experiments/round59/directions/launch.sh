set -eu
shasum -a 256 -c protocol.sha256
case "$1-$2" in
 0-150) ;;
 0-300|1-300|2-300) python3 run.py --check ;;
 *) exit 2 ;;
esac
ssh -o BatchMode=yes cloudml 'set -eu; export CUDA_VISIBLE_DEVICES=0; d=$(mktemp -d); trap "rm -f $d/test.cu $d/test; rmdir $d" EXIT; cat >$d/test.cu; /usr/local/cuda/bin/nvcc -arch=native -O3 $d/test.cu -o $d/test; $d/test '"$1 $2" <directions.cu >"$1-$2.part"
mv "$1-$2.part" "$1-$2.txt"
