set -eu
for f in protocol code solver raw;do shasum -a 256 -c "$f.sha256";done
python3 build.py
shasum -a 256 -c solver.sha256
python3 score.py
shasum -a 256 -c result.sha256
