set -eu
for k in protocol code results;do shasum -a 256 -c "$k.sha256";done
python3 verify.py
shasum -a 256 -c results.sha256
python3 check.py
if [ "${FINITE:-0}" = 1 ];then
 t=$(mktemp -d)
 trap 'rm -f "$t"/*.py "$t"/*.json;rmdir "$t"' EXIT
 cp *.py selected.json "$t"
 (cd "$t" && python3 -B compare.py)
 python3 check.py "$t/results.json"
fi
