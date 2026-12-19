set -eu
for f in protocol forecast-code forecast code raw;do shasum -a 256 -c "$f.sha256";done
python3 forecast.py
python3 build.py
if [ "${FULL:-0}" = 1 ];then sh run.sh;fi
python3 score.py
shasum -a 256 -c forecast.sha256
shasum -a 256 -c raw.sha256
