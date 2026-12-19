set -eu
shasum -a 256 -c protocol.sha256
shasum -a 256 -c code.sha256
shasum -a 256 -c data.sha256
python3 score.py
shasum -a 256 -c result.sha256
