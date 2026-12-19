set -eu
for k in protocol code results;do shasum -a 256 -c "$k.sha256";done
if [ "${FINITE:-0}" = 1 ];then python3 check.py full;else python3 check.py;fi
python3 verify.py
shasum -a 256 -c results.sha256
