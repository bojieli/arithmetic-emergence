set -eu
sh acquire.sh
sh split.sh
python3 split.py
shasum -a 256 -c replay.sha256
