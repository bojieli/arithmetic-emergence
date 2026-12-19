set -eu
shasum -a 256 -c protocol.sha256
python3 run.py
shasum -a 256 -c replay.sha256
