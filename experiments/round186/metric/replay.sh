set -eu
shasum -a 256 -c protocol.sha256
shasum -a 256 -c code.sha256
python3 metric.py
shasum -a 256 -c replay.sha256
