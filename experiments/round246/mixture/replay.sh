set -eu
for k in protocol code results;do shasum -a 256 -c "$k.sha256";done
python3 check.py
if [ "${SOLVE:-0}" = 1 ];then
 t=$(mktemp -d)
 trap 'rm -f "$t"/*.py "$t"/*.cpp "$t"/*.json;rmdir "$t"' EXIT
 cp *.py axis.cpp baseline.json "$t"
 (cd "$t" && python3 -B mix.py)
 python3 check.py "$t/measured.json"
fi
