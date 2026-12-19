set -eu
cd "$(dirname "$0")"
shasum -a 256 -c SHA256SUMS
python3 -B gates.py
python3 -B compare.py
