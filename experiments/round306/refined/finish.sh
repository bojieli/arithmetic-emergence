set -eu
cd "$(dirname "$0")"
cp ../../round300/counter/corrected_results.json comparison.json
python3 -B analyze.py
shasum -a 256 coefficient*.bin comparison.json >data.sha256
shasum -a 256 results.json >result.sha256
sh replay.sh >verification.txt
