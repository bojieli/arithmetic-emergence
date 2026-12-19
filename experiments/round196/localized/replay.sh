set -eu
for file in protocol code extension raw;do shasum -a 256 -c "$file.sha256";done
python3 analyze.py
python3 check.py
shasum -a 256 -c replay.sha256
