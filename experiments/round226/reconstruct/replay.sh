set -eu
shasum -a 256 -c protocol.sha256
shasum -a 256 -c code.sha256
python3 design.py
shasum -a 256 -c code.sha256
python3 trial.py
shasum -a 256 -c result.sha256
