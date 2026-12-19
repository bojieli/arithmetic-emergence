set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256 design.sha256 cycle.sha256
tmp=$(mktemp -d)
trap 'rm -f "$tmp/primary" "$tmp/cycle" "$tmp/real.cpp" "$tmp/cycles.cpp" "$tmp/data"; rmdir "$tmp"' EXIT
c++ -O3 -std=c++17 real.cpp -o "$tmp/primary"
"$tmp/primary" >"$tmp/data"
python3 -B score.py <"$tmp/data" >summary.txt
# Omit the first driver instead of compiling two mains.
sed '/^int main/,$d' real.cpp >"$tmp/real.cpp"
cp cycles.cpp "$tmp"
c++ -O3 -std=c++17 "$tmp/cycles.cpp" -o "$tmp/cycle"
"$tmp/cycle" >"$tmp/data"
python3 -B cycle.py <"$tmp/data"
python3 -B example.py <"$tmp/data"
python3 -B verify.py
