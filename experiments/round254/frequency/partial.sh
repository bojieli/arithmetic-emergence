set -eu
for k in protocol code partial separation;do shasum -a 256 -c "$k.sha256";done
python3 predict.py
python3 analyze.py coarse middle
python3 separation.py
python3 separate_score.py
python3 summary.py
shasum -a 256 -c partial-results.sha256
