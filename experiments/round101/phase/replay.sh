set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 source.sha256 prospective.sha256
python3 run.py "$@"
python3 ratio.py "$@"
python3 check.py
python3 stop.py
shasum -a 256 -c replay.sha256
