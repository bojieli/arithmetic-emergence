set -eu
for f in protocol code raw;do shasum -a 256 -c "$f.sha256";done
python3 audit.py
shasum -a 256 -c result.sha256
