set -eu
for file in protocol code raw;do shasum -a 256 -c "$file.sha256";done
if [ "${FULL_CONTROLS:-0}" = 1 ];then
 python3 uniform.py
 shasum -a 256 -c code.sha256
fi
python3 analyze.py
shasum -a 256 -c replay.sha256
