set -eu
shasum -a 256 -c protocol.sha256
shasum -a 256 -c code.sha256
python3 local.py
shasum -a 256 -c results.sha256
