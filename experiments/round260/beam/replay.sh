set -eu
for f in protocol volume stress weak optical solver code raw;do shasum -a 256 -c "$f.sha256";done
python3 analysis.py weak
if [ "${FULL:-0}" = 1 ];then python3 build.py;python3 indices.py;sh ray.sh;fi
shasum -a 256 -c code.sha256
python3 analysis.py
shasum -a 256 -c result.sha256
