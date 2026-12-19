set -eu
shasum -a 256 *.bin *.log >raw.sha256
python3 analysis.py
shasum -a 256 *.json >result.sha256
sh replay.sh
