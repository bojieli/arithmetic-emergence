set -eu
for f in protocol raw;do shasum -a 256 -c "$f.sha256";done
python3 launch.py
python3 score.py
python3 profile.py
shasum -a 256 -c replay.sha256
