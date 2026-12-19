set -eu
shasum -a 256 -c protocol.sha256
shasum -a 256 -c data.sha256
python3 weights.py
python3 run.py
shasum -a 256 -c replay.sha256
