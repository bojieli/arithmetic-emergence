set -eu
for file in protocol code saturation additional sign raw;do shasum -a 256 -c "$file.sha256";done
python3 analyze.py
python3 score.py
python3 checksign.py
shasum -a 256 -c replay.sha256
