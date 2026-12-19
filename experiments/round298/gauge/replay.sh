set -eu
for f in protocol pulse raw;do shasum -a 256 -c "$f.sha256";done
python3 -B paths.py
python3 -B return.py
if [ "${FULL:-0}" = 1 ];then sh pulse.sh;fi
python3 -B score.py
shasum -a 256 -c raw.sha256
