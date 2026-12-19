set -eu
cd "$(dirname "$0")"
python3 amended_launch.py
python3 amended_analyze.py
shasum -a 256 coefficient*.bin >data.sha256
shasum -a 256 results.json >result.sha256
sh replay.sh >verification.txt
