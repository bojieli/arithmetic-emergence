set -eu
for f in protocol code discrete raw;do shasum -a 256 -c "$f.sha256";done
python3 forecast.py
python3 discrete.py
python3 analyze.py
python3 score_discrete.py
python3 figure.py
shasum -a 256 -c replay.sha256
