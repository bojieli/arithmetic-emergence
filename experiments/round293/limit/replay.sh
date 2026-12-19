set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
tmp=$(mktemp -d)
trap 'rm -f "$tmp/limit" "$tmp/scaling" "$tmp/equation.hpp"; rmdir "$tmp"' EXIT
sed '/^int main/,$d' test.cpp > "$tmp/equation.hpp"
c++ -O3 -std=c++17 test.cpp -o "$tmp/limit"
c++ -O3 -std=c++17 -I"$tmp" scaling.cpp -o "$tmp/scaling"
"$tmp/limit" > table.txt
"$tmp/scaling" > profile.txt
python3 -B check.py
