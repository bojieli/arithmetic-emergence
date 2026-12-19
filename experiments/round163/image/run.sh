set -eu
cd "$(dirname "$0")"
python3 launch.py
python3 analyze.py
shasum -a 256 forecast*.bin forecast*.log >data.sha256
shasum -a 256 results.json >result.sha256
sh replay.sh >verification.txt
