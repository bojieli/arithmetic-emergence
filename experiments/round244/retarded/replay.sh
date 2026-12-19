set -eu
for k in protocol code prediction results;do shasum -a 256 -c "$k.sha256";done
python3 score.py
shasum -a 256 -c results.sha256
if [ "${FINITE:-0}" = 1 ];then
 t=$(mktemp -d)
 trap 'rm -f "$t"/*.py "$t"/*.json;rmdir "$t"' EXIT
 cp *.py launches.json observed.json "$t"
 (cd "$t" && export OPENBLAS_NUM_THREADS=1 && python3 -B predict.py && python3 -B acquire.py && python3 -B score.py)
 python3 check.py "$t/comparison.json"
else python3 check.py comparison.json;fi
