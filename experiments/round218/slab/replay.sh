set -eu
for k in protocol code references raw;do shasum -a 256 -c "$k.sha256";done
if [ "${CHECK_INDICES:-0}" = 1 ];then python3 indices.py;fi
python3 analyze.py
shasum -a 256 -c result.sha256
