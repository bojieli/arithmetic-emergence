set -eu
for k in protocol rank finite weights code;do shasum -a 256 -c "$k.sha256";done
python3 rank.py
python3 bound.py
python3 certificate.py
shasum -a 256 -c proof.sha256
if [ "${FINITE:-0}" = 1 ];then
 work=$(mktemp -d)
 trap 'rm -f "$work/finite.json" "$work/rank.py" "$work/spatial.py";rmdir "$work"' EXIT
 cp rank.py spatial.py "$work"
 (cd "$work" && python3 -B spatial.py)
 python3 check.py "$work/finite.json"
fi
