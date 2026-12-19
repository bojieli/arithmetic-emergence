set -eu
for f in protocol continuum code raw;do shasum -a 256 -c "$f.sha256";done
python3 build.py
python3 predict.py
shasum -a 256 -c code.sha256
python3 analyze.py
shasum -a 256 -c result.sha256
