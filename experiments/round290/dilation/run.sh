set -eu
cd "$(dirname "$0")"
shasum -a 256 -c forecast.sha256
shasum -a 256 -c scoring.sha256
cp ../../round207/dilation/results.json previous.json
python3 -B launch.py
python3 -B analyze.py
shasum -a 256 coefficient*.bin previous.json >data.sha256
shasum -a 256 results.json >result.sha256
sh replay.sh >verification.txt
