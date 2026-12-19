set -eu
shasum -a 256 -c exact-protocol.sha256 exact.sha256
python3 exact.py
python3 certify.py
shasum -a 256 -c exact.sha256
