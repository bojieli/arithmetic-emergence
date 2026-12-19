set -eu
for name in protocol code raw;do shasum -a 256 -c "$name.sha256";done
python3 analyze.py
python3 control.py
shasum -a 256 -c replay.sha256
