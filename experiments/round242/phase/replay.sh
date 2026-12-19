set -eu
for k in protocol code results;do shasum -a 256 -c "$k.sha256";done
python3 check.py
if [ "${FINITE:-0}" = 1 ];then
 t=$(mktemp -d)
 trap 'rm -f "$t"/*.py "$t"/*.json;rmdir "$t"' EXIT
 cp *.py launches.json "$t"
 (cd "$t" && OPENBLAS_NUM_THREADS=1 python3 -B clock.py)
 python3 check.py "$t/results.json"
fi
