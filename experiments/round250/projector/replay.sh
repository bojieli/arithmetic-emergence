set -eu
for k in protocol direct tangent binding data;do shasum -a 256 -c "$k.sha256";done
python3 range.py
python3 witness.py
python3 check.py
shasum -a 256 -c data.sha256
if [ "${SOLVE:-0}" = 1 ] || [ "${FINITE:-0}" = 1 ];then
 t=$(mktemp -d)
 trap 'rm -f "$t"/*.py "$t"/*.cpp "$t"/*.json;rmdir "$t"' EXIT
 cp *.py axis.cpp direct.json tangent.json "$t"
 if [ "${FINITE:-0}" = 1 ];then
  (cd "$t" && export OPENBLAS_NUM_THREADS=1 && python3 -B direct.py && python3 -B tangent.py)
 fi
 (cd "$t" && python3 -B binding.py)
 python3 check.py "$t"
fi
