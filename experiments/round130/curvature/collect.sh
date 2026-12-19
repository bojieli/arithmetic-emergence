set -eu
shasum -a 256 -c protocol.sha256
shasum -a 256 -c code.sha256
if [ "${1:-}" = cloudml ];then
 ssh cloudml 'OPENBLAS_NUM_THREADS=1 python3 -' <bands.py >bands.part
else
 OPENBLAS_NUM_THREADS=1 python3 bands.py >bands.part
fi
mv bands.part bands.json
