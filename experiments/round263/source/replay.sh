set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
for f in find physical drive phases; do python3 -B "$f.py"; done
