set -eu
python3 analyze.py
shasum -a 256 *.bin *.log replay.sh >raw.sha256
shasum -a 256 coarse.json coarse104.json middle.json middle104.json fine104.json summary.json >replay.sha256
sh replay.sh
