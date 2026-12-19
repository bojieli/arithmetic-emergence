set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
python3 build.py
tmp=$(mktemp -d)
trap 'unlink "$tmp/experiment";rmdir "$tmp"' EXIT
c++ -O3 -DMOD=9 -std=c++17 field.cpp -o "$tmp/experiment"
"$tmp/experiment" >observed.txt
