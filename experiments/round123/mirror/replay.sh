set -eu
for f in protocol code raw;do shasum -a 256 -c "$f.sha256";done
python3 analyze.py
python3 check.py
shasum -a 256 -c replay.sha256
