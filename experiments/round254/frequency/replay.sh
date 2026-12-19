set -eu
for k in protocol code raw;do shasum -a 256 -c "$k.sha256";done
python3 predict.py
if [ "${FULL:-0}" = 1 ];then python3 indices.py;python3 spectral.py;python3 uniform.py;fi
shasum -a 256 -c code.sha256
python3 analyze.py
shasum -a 256 -c result.sha256
