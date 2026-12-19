set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 source.sha256
python3 -B grid.py
python3 -B verify.py
