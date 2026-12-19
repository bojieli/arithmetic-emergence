set -eu
for f in protocol code records;do shasum -a 256 -c "$f.sha256";done
python3 bound.py
python3 score.py
