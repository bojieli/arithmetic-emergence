set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
shasum -a 256 -c protocol.sha256 source.sha256
for script in test superpose flow exchange verify; do python3 "$script.py"; done
