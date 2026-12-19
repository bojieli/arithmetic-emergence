set -eu
for name in protocol code retarded raw frozen;do shasum -a 256 -c "$name.sha256";done
python3 held.py
python3 dynamic_score.py
python3 figure.py
shasum -a 256 -c replay.sha256
