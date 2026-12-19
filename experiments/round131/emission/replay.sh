set -eu
for f in code protocol raw;do shasum -a 256 -c "$f.sha256";done
python3 charged.py
shasum -a 256 -c replay.sha256
