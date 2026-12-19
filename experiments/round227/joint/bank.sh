set -eu
tmp=$(mktemp -d)
trap 'unlink "$tmp/tangent"; rmdir "$tmp"' EXIT
c++ -O3 -std=c++17 tangent.cpp -o "$tmp/tangent"
python3 library.py "$tmp/tangent"
