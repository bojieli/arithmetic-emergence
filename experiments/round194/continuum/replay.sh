set -eu
for file in protocol code extra raw;do shasum -a 256 -c "$file.sha256";done
python3 analyze.py
python3 compare.py
shasum -a 256 -c replay.sha256
