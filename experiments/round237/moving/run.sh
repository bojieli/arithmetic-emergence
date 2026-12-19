set -eu
cd "$(dirname "$0")"
python3 adjoint.py
python3 launch.py
python3 analyze.py
shasum -a 256 coefficient*.bin >data.sha256
shasum -a 256 results.json >result.sha256
sh replay.sh >verification.txt
