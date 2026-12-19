set -eu
shasum -a 256 -c limit.sha256
python3 limit.py
shasum -a 256 -c limit.sha256
