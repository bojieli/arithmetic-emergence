set -eu
shasum -a 256 -c protocol.sha256
shasum -a 256 -c data.sha256
python3 run.py
python3 lattice.py
shasum -a 256 -c replay.sha256
