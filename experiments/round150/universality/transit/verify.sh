set -eu
shasum -a 256 *.log *.bin analyze.py replay.sh finite.py >raw.sha256
shasum -a 256 *.json >replay.sha256
sh replay.sh
python3 freeze.py
python3 portable.py
