set -eu
sh acquire.sh
python3 run.py
shasum -a 256 -c replay.sha256
