set -eu
for f in protocol integral feedback additional reduced raw;do shasum -a 256 -c "$f.sha256";done
python3 analyze.py
python3 check.py
(cd ray;shasum -a 256 -c protocol.sha256;shasum -a 256 -c code.sha256;python3 score.py)
shasum -a 256 -c replay.sha256
