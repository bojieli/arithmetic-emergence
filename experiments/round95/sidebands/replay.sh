set -eu
shasum -a 256 -c protocol.sha256
shasum -a 256 -c finite.sha256
python3 run.py
python3 finite.py
shasum -a 256 -c replay.sha256
