set -eu
python3 analyze.py
python3 score.py
python3 checksign.py
shasum -a 256 *.dat checksign.py replay.sh >raw.sha256
shasum -a 256 *.json >replay.sha256
sh replay.sh
