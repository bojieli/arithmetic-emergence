set -eu
for name in protocol even code raw;do shasum -a 256 -c "$name.sha256";done
python3 polynomial.py
python3 score.py
python3 evaluate.py
shasum -a 256 -c replay.sha256
