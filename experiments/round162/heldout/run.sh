set -eu
cd "$(dirname "$0")"
python3 launch.py
python3 reduce.py
shasum -a 256 absolute.json forecast*.bin >frozen.sha256
python3 acquire.py
python3 analyze.py
shasum -a 256 packet*.bin packet*.log >data.sha256
shasum -a 256 results.json >result.sha256
sh replay.sh >verification.txt
