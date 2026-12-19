set -eu
python3 run.py >/dev/null
python3 diagnostic.py >/dev/null
python3 summary.py
python3 figure.py
shasum -a 256 raw?.txt raw3.try0 n??_?.txt results.json > data.sha256
for name in protocol scoring data; do shasum -a 256 -c "$name.sha256" >/dev/null; done
