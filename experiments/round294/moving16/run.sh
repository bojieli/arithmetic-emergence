set -eu
cd "$(dirname "$0")"
cp ../../round237/moving/results.json previous.json
python3 -B launch.py
python3 -B analyze.py
shasum -a 256 previous.json coefficient*.bin >data.sha256
shasum -a 256 results.json >result.sha256
sh replay.sh >verification.txt
