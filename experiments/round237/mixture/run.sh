set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
python3 build.py
tmp=$(mktemp -d)
trap 'unlink "$tmp/test";rmdir "$tmp"' EXIT
c++ -O3 -std=c++17 mixed.cpp -o "$tmp/test"
"$tmp/test" <mixed.in >mixed.txt
