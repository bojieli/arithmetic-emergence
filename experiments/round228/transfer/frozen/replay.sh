set -eu
for k in protocol code data;do shasum -a 256 -c "$k.sha256";done
python3 test.py
shasum -a 256 -c result.sha256
