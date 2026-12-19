set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 readout.sha256 empty.sha256
for p in test intensity empty variation verify; do python3 -B "$p.py"; done
