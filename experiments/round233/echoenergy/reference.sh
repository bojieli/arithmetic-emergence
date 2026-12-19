set -eu
tmp=$(mktemp -d)
trap 'unlink "$tmp/reference";rmdir "$tmp"' EXIT
c++ -O3 -std=c++17 reference.cpp -o "$tmp/reference"
python3 reference.py | "$tmp/reference" >reference.txt
