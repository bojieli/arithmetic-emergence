set -eu
for k in protocol code score raw;do shasum -a 256 -c "$k.sha256";done
python3 clock.py
python3 analyze.py
shasum -a 256 -c result.sha256
