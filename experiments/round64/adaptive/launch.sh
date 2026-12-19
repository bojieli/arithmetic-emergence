set -eu
shasum -a 256 -c protocol.sha256
case "$1" in
 1) q=1; v=35 ;;
 35|27) q=0; v="$1"; python3 run.py --check ;;
 *) exit 2 ;;
esac
ssh -o BatchMode=yes cloudml 'set -eu; export CUDA_VISIBLE_DEVICES=0; d=$(mktemp -d); trap "rm -f $d/test.cu $d/test; rmdir $d" EXIT; cat >$d/test.cu; /usr/local/cuda/bin/nvcc -arch=native -O3 $d/test.cu -o $d/test; $d/test '"$q $v" <adaptive.cu >"$1.part"
mv "$1.part" "$1.bin"
