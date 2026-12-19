set -eu
cd "$(dirname "$0")"
cp ../../round203/limit/results.json continuum.json
cp ../../round198/refined/results.json lattice.json
python3 analyze.py
shasum -a 256 lattice.json continuum.json >data.sha256
shasum -a 256 results.json >result.sha256
sh replay.sh >verification.txt
