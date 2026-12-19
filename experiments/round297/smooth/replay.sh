set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
tmp=$(mktemp -d)
trap 'rm -f "$tmp/s" "$tmp/f"; rmdir "$tmp"' EXIT
c++ -O3 -std=c++17 full.cpp -o "$tmp/f"
"$tmp/f" > ref.txt
c++ -O3 -std=c++17 smooth.cpp -o "$tmp/s"
"$tmp/s" > data.txt
python3 score.py
