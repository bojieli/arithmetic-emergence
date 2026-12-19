set -eu
for f in protocol code raw;do shasum -a 256 -c "$f.sha256";done
if [ "${FULL:-0}" = 1 ];then python3 build.py;python3 indices.py;fi
shasum -a 256 -c code.sha256
python3 analyze.py
shasum -a 256 -c result.sha256
