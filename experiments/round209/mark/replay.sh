set -eu
cd "$(dirname "$0")"
shasum -a 256 -c protocol.sha256
python3 build.py
tmp=$(mktemp -d)
trap 'rm -f "$tmp/probe"; rmdir "$tmp"' EXIT
for w in 10 20;do
 c++ -std=c++17 -O2 -DWIDTH=$w field.cpp -o "$tmp/probe"
 "$tmp/probe"
done >raw.txt
python3 score.py >summary.txt
cat summary.txt
shasum -a 256 -c margin.sha256
python3 margin.py
