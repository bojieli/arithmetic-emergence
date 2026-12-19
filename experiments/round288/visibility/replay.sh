set -eu
for key in protocol design code raw;do shasum -a 256 -c "$key.sha256";done
if [ "${FULL:-0}" = 1 ];then sh run.sh;fi
python3 score.py
shasum -a 256 -c raw.sha256
