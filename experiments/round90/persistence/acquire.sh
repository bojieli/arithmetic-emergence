set -eu
shasum -a 256 -c protocol.sha256
python3 prepare.py
shasum -a 256 cases.json small.json >selection.sha256
python3 launch.py
