set -eu
for f in protocol odd raw;do shasum -a 256 -c "$f.sha256";done
python3 score.py
if [ "${FULL:-0}" = 1 ];then
 export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
 work=$(mktemp -d)
 trap 'rm -f "$work/"*.json "$work/"*.py;rmdir "$work"' EXIT
 cp *.py rules.json previous.json operators.json "$work"
 (cd "$work";python3 odd.py;python3 reflection.py;python3 score.py)
fi
