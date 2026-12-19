set -eu
shasum -a 256 *.bin *.log >raw.sha256
python3 analyze.py
shasum -a 256 coarse.json middle.json *-comparison.json >result.sha256
sh replay.sh
