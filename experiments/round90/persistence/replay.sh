set -eu
shasum -a 256 -c initial.sha256
shasum -a 256 -c protocol.sha256
shasum -a 256 -c selection.sha256
shasum -a 256 -c data.sha256
python3 run.py
python3 action.py
python3 figure.py
shasum -a 256 -c replay.sha256
