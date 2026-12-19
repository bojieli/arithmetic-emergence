set -eu
for name in protocol code image images raw;do shasum -a 256 -c "$name.sha256";done
python3 forecast.py
python3 analyze.py
python3 image.py
python3 profile.py
shasum -a 256 -c replay.sha256
