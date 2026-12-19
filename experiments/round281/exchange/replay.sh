set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
python3 -B panel.py
python3 -B checks.py
