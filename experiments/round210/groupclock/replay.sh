set -eu
for f in protocol code static precision raw;do shasum -a 256 -c "$f.sha256";done
python3 score.py
python3 higher.py
python3 static.py
shasum -a 256 -c replay.sha256
