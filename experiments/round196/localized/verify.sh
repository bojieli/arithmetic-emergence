set -eu
python3 check.py
shasum -a 256 *.dat check.py replay.sh >raw.sha256
shasum -a 256 results.json limit.json >replay.sha256
sh replay.sh
