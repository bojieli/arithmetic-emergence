set -eu
cd "$(dirname "$0")"
cp ../../round237/moving/results.json moving.json
shasum -a 256 moving.json >data.sha256
python3 -B analyze.py
shasum -a 256 results.json >result.sha256
sh replay.sh >verification.txt
