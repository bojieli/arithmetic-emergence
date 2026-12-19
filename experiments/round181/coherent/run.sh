set -eu
cd "$(dirname "$0")"
python3 launch.py predict
shasum -a 256 forecast*.bin coefficients.json >frozen.sha256
python3 launch.py measure
python3 analyze.py
shasum -a 256 packet*.bin packet*.log >data.sha256
shasum -a 256 results.json >result.sha256
sh replay.sh >verification.txt
