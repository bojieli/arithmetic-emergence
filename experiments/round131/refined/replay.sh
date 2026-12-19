set -eu
for name in protocol code images periodic raw;do shasum -a 256 -c "$name.sha256";done
python3 forecast.py
python3 periodic.py
python3 analyze.py
python3 compare.py
python3 figure.py
shasum -a 256 -c replay.sha256
