set -eu
python3 build.py
tmp=$(mktemp -d)
trap 'unlink "$tmp/field"; rmdir "$tmp"' EXIT
c++ -O3 -std=c++17 field.cpp -o "$tmp/field"
python3 acquisition.py "$tmp/field"
